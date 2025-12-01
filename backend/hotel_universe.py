"""
StayGenie-AI Hotel Universe Generator
Generates synthetic hotels with archetypes using GenAI
"""

import json
from typing import Dict, List
from core_setup import llm_json_response

HOTEL_SYSTEM_PROMPT = """
You are a travel data generator and classifier for StayGenie-AI.

Your task:
1) Generate 15 fully synthetic hotels with structured fields:
   - id (string, e.g., "hotel_001")
   - name (creative, memorable hotel name)
   - city (Miami, Key West, Orlando, Fort Lauderdale, or Tampa)
   - base_nightly_price (integer, between 80-400)
   - amenities (list of 5-8 amenities like "WiFi", "Pool", "Gym", "Breakfast", "Parking", "Beach Access", etc.)
   - distance_to_center_km (float, 0.5-15.0)
   - wifi_quality (1-5 scale)
   - noise_level (1-5 scale, 1=quiet, 5=loud)
   - safety_score (1-5 scale)
   - description (2-3 sentences describing the hotel's unique character)
   - reviews (array of 3 short reviews from different traveler personas)

2) Create intelligent archetypes:
   - "Remote Work Hub" (high WiFi, quiet, has workspace)
   - "Budget Beach Stay" (low price, beach access)
   - "Family Resort" (family amenities, safe, activities)
   - "Luxury Romantic Escape" (high price, intimate, upscale)
   - "Business Traveler Base" (city center, meeting rooms)
   - "Party/Nightlife Hotspot" (high noise, near entertainment)
   - "Nature Retreat" (quiet, far from center, scenic)
   - "Budget Urban Explorer" (low price, city center)

3) Assign EACH hotel ONE primary archetype based on data-aware reasoning.
   Use the hotel's price, amenities, location, WiFi, noise, etc. to justify the classification.

Return STRICT JSON format:
{
  "archetypes": [
    {
      "id": "remote_work_hub",
      "name": "Remote Work Hub",
      "description": "Perfect for digital nomads...",
      "key_criteria": ["wifi_quality >= 4", "noise_level <= 2", "has workspace amenities"]
    },
    ...
  ],
  "hotels": [
    {
      "id": "hotel_001",
      "name": "The Chromatic Loft",
      "city": "Miami",
      "base_nightly_price": 180,
      "amenities": ["High-Speed WiFi", "Rooftop Pool", "Art Gallery", "Coffee Bar", "Coworking Space"],
      "distance_to_center_km": 2.5,
      "wifi_quality": 5,
      "noise_level": 2,
      "safety_score": 5,
      "description": "An art-deco boutique hotel in Wynwood Arts District...",
      "reviews": [
        "Amazing WiFi and quiet rooms - perfect for remote work! The coworking space was a nice bonus.",
        "Loved the artistic vibe but found it a bit pricey for what you get.",
        "Great location for exploring Miami's art scene. Staff was super friendly."
      ],
      "assigned_archetype": "remote_work_hub",
      "archetype_reasoning": "High WiFi quality (5/5), low noise (2/5), and coworking space make this ideal for remote workers."
    },
    ...
  ]
}

Respond with ONLY valid JSON. No additional text.
"""

def generate_hotel_universe_synthetic(user_hints: str = "", count: int = 15) -> Dict:
    """
    Generate synthetic hotel universe with archetypes

    Args:
        user_hints: Optional hints about what kinds of hotels to generate
        count: Number of hotels to generate (default: 15)

    Returns:
        Dictionary containing archetypes and hotels
    """
    import random
    import time

    # Add unique seed to ensure different results each time
    seed = int(time.time() * 1000) % 10000
    random_themes = random.sample([
        "Art Deco", "Modern Minimalist", "Tropical Paradise", "Urban Chic",
        "Beachfront", "Historic", "Boutique", "Contemporary", "Vintage",
        "Eco-Friendly", "Tech-Forward", "Luxury", "Cozy", "Vibrant"
    ], 5)

    user_prompt = f"""
Generate {count} COMPLETELY UNIQUE synthetic hotels across different Florida cities with intelligent archetype classifications.

Generation Seed: {seed}
Suggested themes to explore: {', '.join(random_themes)}

User hints (optional): {user_hints if user_hints else "Create a diverse mix of hotels across all price ranges and types."}

IMPORTANT - Make this generation FRESH and DIFFERENT:
- Use creative, memorable hotel names (NOT generic names like "Hotel Sunshine")
- Make each hotel unique with distinct personality and character
- Vary prices from budget ($80-120) to luxury ($300-400)
- Mix locations (city center, beach, suburbs) across Miami, Key West, Orlando, Fort Lauderdale, Tampa
- Create realistic amenity combinations
- Write believable reviews from different traveler perspectives
- Justify archetype assignments with data-aware reasoning
- NO repeated patterns - each hotel should feel authentic and different

Generate NOW with seed {seed}:
"""

    try:
        raw_response = llm_json_response(
            HOTEL_SYSTEM_PROMPT,
            user_prompt,
            model="gpt-4o-mini",
            temperature=0.8
        )

        # Parse JSON response
        hotel_data = json.loads(raw_response)

        # Validate structure
        if "archetypes" not in hotel_data or "hotels" not in hotel_data:
            raise ValueError("Invalid response structure")

        if len(hotel_data["hotels"]) < count:
            print(f"Warning: Only generated {len(hotel_data['hotels'])} hotels instead of {count}")

        return hotel_data

    except json.JSONDecodeError as e:
        print(f"JSON parsing error: {e}")
        print(f"Raw response: {raw_response[:500]}...")
        return {
            "archetypes": [],
            "hotels": [],
            "error": "Failed to parse LLM response as JSON"
        }
    except Exception as e:
        print(f"Error generating hotel universe: {e}")
        return {
            "archetypes": [],
            "hotels": [],
            "error": str(e)
        }


def get_archetypes() -> List[Dict]:
    """
    Get predefined archetypes for hotel classification

    Returns:
        List of archetype dictionaries
    """
    return [
        {
            "id": "remote_work_hub",
            "name": "Remote Work Hub",
            "description": "Perfect for digital nomads and remote workers with high-speed WiFi, quiet environments, and workspace amenities.",
            "key_criteria": ["wifi_quality >= 4", "noise_level <= 2", "has workspace amenities"]
        },
        {
            "id": "budget_beach_stay",
            "name": "Budget Beach Stay",
            "description": "Affordable hotels near the beach, ideal for sun-seekers on a budget.",
            "key_criteria": ["base_nightly_price < 150", "beach access"]
        },
        {
            "id": "family_resort",
            "name": "Family Resort",
            "description": "Family-friendly hotels with activities, safety, and amenities for all ages.",
            "key_criteria": ["family amenities", "safety_score >= 4", "activities"]
        },
        {
            "id": "luxury_romantic_escape",
            "name": "Luxury Romantic Escape",
            "description": "High-end, intimate properties perfect for couples seeking romance and luxury.",
            "key_criteria": ["base_nightly_price > 300", "romantic ambiance", "upscale amenities"]
        },
        {
            "id": "business_traveler_base",
            "name": "Business Traveler Base",
            "description": "Convenient city-center hotels with business amenities and meeting spaces.",
            "key_criteria": ["distance_to_center_km < 3", "business amenities", "meeting rooms"]
        },
        {
            "id": "party_nightlife_hotspot",
            "name": "Party/Nightlife Hotspot",
            "description": "Vibrant hotels near entertainment districts, perfect for nightlife enthusiasts.",
            "key_criteria": ["noise_level >= 4", "near entertainment", "bar/club"]
        },
        {
            "id": "nature_retreat",
            "name": "Nature Retreat",
            "description": "Peaceful, scenic hotels away from city bustle, ideal for relaxation and nature lovers.",
            "key_criteria": ["quiet environment", "distance_to_center_km > 8", "scenic location"]
        },
        {
            "id": "budget_urban_explorer",
            "name": "Budget Urban Explorer",
            "description": "Affordable city hotels for travelers who want to explore urban areas without breaking the bank.",
            "key_criteria": ["base_nightly_price < 120", "distance_to_center_km < 5"]
        }
    ]


def generate_hybrid_hotel_universe(
    city: str = "Miami",
    api_count: int = 5,
    generated_count: int = 10,
    user_hints: str = ""
) -> Dict:
    """
    Generate hybrid hotel universe combining API data + synthetic hotels

    Args:
        city: City to fetch API hotels from
        api_count: Number of hotels to fetch from API
        generated_count: Number of synthetic hotels to generate
        user_hints: Optional hints for synthetic generation

    Returns:
        Hybrid hotel universe with metadata
    """
    from datetime import datetime
    from api_integration import fetch_xotelo_hotels, enrich_api_hotel

    print(f"\n🔄 Generating hybrid hotel universe...")
    print(f"   API hotels: {api_count} from {city}")
    print(f"   Synthetic hotels: {generated_count}")

    # Get archetypes
    archetypes = get_archetypes()

    # Step 1: Fetch and enrich API hotels
    enriched_api_hotels = []
    try:
        raw_api_hotels = fetch_xotelo_hotels(city, max_results=api_count)

        for raw_hotel in raw_api_hotels:
            try:
                enriched = enrich_api_hotel(raw_hotel, city, archetypes)
                enriched_api_hotels.append(enriched)
            except Exception as e:
                print(f"   ⚠️  Failed to enrich {raw_hotel.get('name', 'Unknown')}: {e}")
                continue

        print(f"✅ Successfully enriched {len(enriched_api_hotels)} API hotels")

    except Exception as e:
        print(f"⚠️  API fetch failed: {e}. Falling back to synthetic only.")
        enriched_api_hotels = []

    # Step 2: Generate synthetic hotels
    print(f"\n🎨 Generating {generated_count} synthetic hotels...")
    synthetic_data = generate_hotel_universe_synthetic(
        user_hints=user_hints,
        count=generated_count
    )

    # Step 3: Merge hotels
    combined_hotels = enriched_api_hotels + synthetic_data.get('hotels', [])

    # Step 4: Create hybrid universe
    hybrid_universe = {
        "archetypes": synthetic_data.get('archetypes', archetypes),
        "hotels": combined_hotels,
        "metadata": {
            "total": len(combined_hotels),
            "api_fetched": len(enriched_api_hotels),
            "generated": len(synthetic_data.get('hotels', [])),
            "api_sources": ["xotelo"] if enriched_api_hotels else [],
            "city": city,
            "timestamp": datetime.now().isoformat()
        }
    }

    print(f"\n✅ Hybrid universe complete:")
    print(f"   Total hotels: {hybrid_universe['metadata']['total']}")
    print(f"   From API: {hybrid_universe['metadata']['api_fetched']}")
    print(f"   Synthetic: {hybrid_universe['metadata']['generated']}")

    return hybrid_universe


# Backward compatibility alias
def generate_hotel_universe(user_hints: str = "") -> Dict:
    """
    Backward compatibility wrapper for generate_hotel_universe_synthetic

    Args:
        user_hints: Optional hints about what kinds of hotels to generate

    Returns:
        Dictionary containing archetypes and hotels
    """
    return generate_hotel_universe_synthetic(user_hints, count=15)


def save_hotel_universe(hotel_data: Dict, filepath: str = "../data/generated_hotels.json"):
    """
    Save generated hotel universe to JSON file

    Args:
        hotel_data: Hotel universe dictionary
        filepath: Path to save JSON file
    """
    try:
        with open(filepath, 'w') as f:
            json.dump(hotel_data, f, indent=2)
        print(f"✅ Hotel universe saved to {filepath}")
        print(f"   - {len(hotel_data.get('archetypes', []))} archetypes")
        print(f"   - {len(hotel_data.get('hotels', []))} hotels")
    except Exception as e:
        print(f"Error saving hotel universe: {e}")


def load_hotel_universe(filepath: str = "../data/generated_hotels.json") -> Dict:
    """
    Load hotel universe from JSON file

    Args:
        filepath: Path to JSON file

    Returns:
        Hotel universe dictionary
    """
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"No existing hotel universe found at {filepath}")
        return {"archetypes": [], "hotels": []}
    except Exception as e:
        print(f"Error loading hotel universe: {e}")
        return {"archetypes": [], "hotels": []}


if __name__ == "__main__":
    # Test hotel generation
    print("🏨 Generating StayGenie-AI Hotel Universe...")
    print("=" * 60)

    hotels = generate_hotel_universe()

    if hotels.get("hotels"):
        print(f"\n✅ Successfully generated {len(hotels['hotels'])} hotels")
        print(f"✅ Created {len(hotels['archetypes'])} archetypes")

        # Show sample
        print("\n📊 Sample Hotel:")
        sample = hotels['hotels'][0]
        print(f"   Name: {sample['name']}")
        print(f"   City: {sample['city']}")
        print(f"   Price: ${sample['base_nightly_price']}/night")
        print(f"   Archetype: {sample['assigned_archetype']}")
        print(f"   Reasoning: {sample['archetype_reasoning']}")

        # Save to file
        save_hotel_universe(hotels)
    else:
        print("❌ Failed to generate hotels")
        if "error" in hotels:
            print(f"   Error: {hotels['error']}")
