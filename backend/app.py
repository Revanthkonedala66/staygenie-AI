"""
StayGenie-AI Flask Backend
GenAI-first hotel discovery system
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import os
import sys

# Add backend to path
sys.path.append(os.path.dirname(__file__))

from hotel_universe import generate_hotel_universe, generate_hybrid_hotel_universe, generate_hotel_universe_synthetic, load_hotel_universe, save_hotel_universe
from debate_agents import run_debate
from persona_modeler import PersonaModeler
from trip_composer import compose_trip
from meta_orchestrator import MetaOrchestrator

app = Flask(__name__,template_folder='../frontend/templates',static_folder='../frontend/static')
CORS(app)

# Initialize components
persona_modeler = PersonaModeler()
meta_orchestrator = MetaOrchestrator()

# Global state (in production, use Redis or database)
app_state = {
    "hotel_universe": None,
    "conversation_history": [],
    "user_persona": None
}


@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "StayGenie-AI",
        "version": "1.0.0"
    })


@app.route('/api/hotels/generate', methods=['POST'])
def generate_hotels():
    """Generate hybrid (API + synthetic) or purely synthetic hotel universe"""
    try:
        data = request.json or {}
        user_hints = data.get('hints', '')
        city = data.get('city', 'Miami')  # City for API hotels
        use_api = data.get('use_api', True)  # Toggle API fetching

        print(f"\n🏨 Generating new hotel universe...")
        print(f"   Mode: {'Hybrid (API + Synthetic)' if use_api else 'Synthetic Only'}")
        print(f"   City: {city}")
        print(f"   Hints: {user_hints[:50]}..." if len(user_hints) > 50 else f"   Hints: {user_hints}")

        # Generate hotels based on mode
        if use_api:
            # Hybrid mode: 5 API + 10 synthetic
            print(f"   Fetching 5 hotels from Xotelo API + generating 10 synthetic")
            hotel_universe = generate_hybrid_hotel_universe(
                city=city,
                api_count=5,
                generated_count=10,
                user_hints=user_hints
            )
        else:
            # Synthetic only mode: 15 generated
            print(f"   Generating 15 synthetic hotels")
            hotel_universe = generate_hotel_universe_synthetic(
                user_hints=user_hints,
                count=15
            )

        # Check for errors
        if "error" in hotel_universe:
            print(f"❌ Generation error: {hotel_universe['error']}")
            return jsonify({
                "success": False,
                "error": hotel_universe['error']
            }), 500

        hotel_count = len(hotel_universe.get('hotels', []))
        archetype_count = len(hotel_universe.get('archetypes', []))
        metadata = hotel_universe.get('metadata', {})

        # Print summary
        if use_api and metadata:
            api_count = metadata.get('api_fetched', 0)
            synthetic_count = metadata.get('generated', 0)
            print(f"✅ Generated {hotel_count} hotels ({api_count} from API, {synthetic_count} synthetic)")
        else:
            print(f"✅ Generated {hotel_count} hotels, {archetype_count} archetypes")

        # Save to state and file
        app_state["hotel_universe"] = hotel_universe
        save_hotel_universe(hotel_universe, '../data/generated_hotels.json')

        print(f"✅ Saved to file and updated app state")

        # Create response message
        if use_api and metadata:
            message = f"Generated {metadata.get('total', hotel_count)} hotels ({metadata.get('api_fetched', 0)} from API, {metadata.get('generated', 0)} synthetic)"
        else:
            message = f"Generated {hotel_count} hotels with {archetype_count} archetypes"

        return jsonify({
            "success": True,
            "data": hotel_universe,
            "message": message
        })

    except Exception as e:
        print(f"❌ Exception in generate_hotels: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/hotels', methods=['GET'])
def get_hotels():
    """Get current hotel universe"""
    try:
        if not app_state["hotel_universe"]:
            # Try to load from file
            app_state["hotel_universe"] = load_hotel_universe('../data/generated_hotels.json')

        return jsonify({
            "success": True,
            "data": app_state["hotel_universe"]
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/recommend', methods=['POST'])
def get_recommendation():
    """Get hotel recommendations with multi-agent debate"""
    try:
        data = request.json
        user_query = data.get('query', '')
        user_profile = data.get('profile', {})

        if not app_state["hotel_universe"] or not app_state["hotel_universe"].get("hotels"):
            return jsonify({
                "success": False,
                "error": "No hotels available. Please generate hotels first."
            }), 400

        # Update conversation history
        app_state["conversation_history"].append({
            "role": "user",
            "content": user_query
        })

        # Update user persona
        app_state["user_persona"] = persona_modeler.update_persona(
            app_state["user_persona"],
            app_state["conversation_history"]
        )

        # Run meta-orchestrator to decide processing mode
        routing = meta_orchestrator.decide_routing(
            user_query,
            app_state["user_persona"]
        )

        # Run multi-agent debate
        debate_result = run_debate(
            app_state["hotel_universe"],
            user_query,
            app_state["user_persona"]
        )

        # Update conversation
        app_state["conversation_history"].append({
            "role": "assistant",
            "content": debate_result.get("mediator_view", "")
        })

        return jsonify({
            "success": True,
            "data": {
                "recommendation": debate_result,
                "persona": app_state["user_persona"],
                "routing": routing
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/itinerary', methods=['POST'])
def generate_itinerary():
    """Generate trip itinerary for selected hotel"""
    try:
        data = request.json
        hotel_id = data.get('hotel_id')
        days = data.get('days', 3)
        trip_info = data.get('trip_info', {})

        # Find hotel
        hotels = app_state["hotel_universe"].get("hotels", [])
        hotel = next((h for h in hotels if h["id"] == hotel_id), None)

        if not hotel:
            return jsonify({
                "success": False,
                "error": "Hotel not found"
            }), 404

        # Generate itinerary
        itinerary = compose_trip(
            hotel,
            app_state["user_persona"] or {},
            trip_info,
            days
        )

        return jsonify({
            "success": True,
            "data": itinerary
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/persona', methods=['GET'])
def get_persona():
    """Get current user persona"""
    return jsonify({
        "success": True,
        "data": app_state["user_persona"]
    })


@app.route('/api/reset', methods=['POST'])
def reset_session():
    """Reset conversation and persona"""
    app_state["conversation_history"] = []
    app_state["user_persona"] = None

    return jsonify({
        "success": True,
        "message": "Session reset successfully"
    })


@app.route('/api/group/recommend', methods=['POST'])
def group_recommend():
    """Generate group recommendations using collaborative synthesis"""
    try:
        from collaborative_synthesis import run_collaborative_synthesis

        data = request.json or {}
        group_members = data.get('group_members', [])

        if not group_members or len(group_members) < 2:
            return jsonify({
                "success": False,
                "error": "At least 2 group members required"
            }), 400

        if not app_state["hotel_universe"] or not app_state["hotel_universe"].get("hotels"):
            return jsonify({
                "success": False,
                "error": "No hotels available. Please generate hotels first."
            }), 400

        print(f"\n🤝 Processing group recommendation for {len(group_members)} members...")

        # Run collaborative synthesis
        synthesis = run_collaborative_synthesis(
            group_members,
            app_state["hotel_universe"]
        )

        if "error" in synthesis:
            return jsonify({
                "success": False,
                "error": synthesis["error"]
            }), 500

        return jsonify({
            "success": True,
            "data": synthesis,
            "message": f"Generated {len(synthesis.get('recommendations', []))} consensus hotels for group of {len(group_members)}"
        })

    except Exception as e:
        print(f"❌ Error in group recommendation: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == '__main__':
    print("🚀 Starting StayGenie-AI Backend...")
    print("=" * 60)
    print("📍 http://localhost:5001")
    print("=" * 60)

    # Load existing hotels if available
    app_state["hotel_universe"] = load_hotel_universe('../data/generated_hotels.json')
    if app_state["hotel_universe"].get("hotels"):
        print(f"✅ Loaded {len(app_state['hotel_universe']['hotels'])} existing hotels")
    else:
        print("⚠️  No existing hotels found. Generate via /api/hotels/generate")

    app.run(debug=True, host='0.0.0.0', port=5001)
