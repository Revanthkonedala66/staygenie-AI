"""
StayGenie-AI Collaborative Preference Synthesis Agent
Multi-user group recommendation with conflict resolution
"""

import json
from typing import List, Dict, Any
from core_setup import llm_chat, llm_json_response

GROUP_SYNTHESIS_SYSTEM_PROMPT = """
You are the Group Synthesis Agent for StayGenie-AI, specializing in multi-user travel planning.

Your role:
- Analyze multiple travelers' preferences simultaneously
- Identify common ground and conflicts between group members
- Find Pareto optimal hotel solutions (no one can be better off without hurting another)
- Propose creative compromises that satisfy weighted preferences
- Explain trade-offs transparently

For each group member, you receive:
- Persona (risk tolerance, budget, accessibility needs, travel style, hotel preferences)
- Priority level (must-have vs nice-to-have)
- Relationship to group (parent, teen, grandparent, friend, etc.)

Your output must:
1. Identify shared preferences (common ground)
2. Flag conflicts with severity (minor/moderate/critical)
3. Propose 3 consensus hotels with member-specific explanations
4. Explain accepted trade-offs for each member

Be creative in finding compromises. Think about:
- Spatial solutions (quiet wing + nightlife nearby)
- Temporal solutions (work hours quiet + evening activities)
- Amenity substitutions (pool vs beach, coworking vs room desk)
"""

def analyze_group_conflicts(personas: List[Dict], hotel_universe: Dict) -> Dict[str, Any]:
    """
    Identify conflicts between group members' preferences

    Args:
        personas: List of user personas with priorities
        hotel_universe: Available hotels

    Returns:
        Conflict analysis with severity levels
    """
    try:
        prompt = f"""
Analyze conflicts between these {len(personas)} travelers:

{json.dumps(personas, indent=2)}

Identify:
1. **Shared preferences** (what everyone wants)
2. **Minor conflicts** (preferences that can coexist with creativity)
3. **Moderate conflicts** (require trade-offs but solvable)
4. **Critical conflicts** (may need separate hotels/rooms)

Return JSON:
{{
  "shared_preferences": ["wifi", "safety", "central location"],
  "conflicts": [
    {{
      "type": "minor|moderate|critical",
      "members": ["Person A", "Person B"],
      "issue": "Person A wants quiet (noise ≤1), Person B wants nightlife (noise ≥4)",
      "potential_solutions": ["Hotel with quiet wing + nightlife district 1km away"]
    }}
  ],
  "compatibility_score": 0.0-1.0
}}
"""

        raw_response = llm_json_response(
            GROUP_SYNTHESIS_SYSTEM_PROMPT,
            prompt,
            model="gpt-4o-mini",
            temperature=0.4
        )

        # Parse JSON with fallback
        try:
            analysis = json.loads(raw_response)
        except json.JSONDecodeError:
            if "```json" in raw_response:
                json_match = raw_response.split("```json")[1].split("```")[0]
                analysis = json.loads(json_match.strip())
            elif "```" in raw_response:
                json_match = raw_response.split("```")[1].split("```")[0]
                analysis = json.loads(json_match.strip())
            else:
                raise

        return analysis

    except Exception as e:
        print(f"Error analyzing conflicts: {e}")
        return {
            "shared_preferences": [],
            "conflicts": [],
            "compatibility_score": 0.5
        }


def synthesize_group_recommendations(
    personas: List[Dict],
    hotel_universe: Dict,
    conflict_analysis: Dict
) -> Dict[str, Any]:
    """
    Generate Pareto optimal hotel recommendations for group

    Args:
        personas: List of user personas
        hotel_universe: Available hotels
        conflict_analysis: Identified conflicts

    Returns:
        3 consensus hotels with member-specific explanations
    """
    try:
        # Extract hotel data for analysis
        hotels = hotel_universe.get('hotels', [])

        prompt = f"""
Find 3 Pareto optimal hotels for this group of {len(personas)} travelers.

**Group Members:**
{json.dumps([{
    'name': p.get('name', f"Person {i+1}"),
    'persona': p.get('persona', {}),
    'priorities': p.get('priorities', {})
} for i, p in enumerate(personas)], indent=2)}

**Conflict Analysis:**
{json.dumps(conflict_analysis, indent=2)}

**Available Hotels:**
{json.dumps(hotels, indent=2)}

For each of 3 recommended hotels, provide:
{{
  "hotel_id": "hotel_XXX",
  "hotel_name": "Name",
  "pareto_score": 0.0-1.0,
  "member_fit": {{
    "Person 1": {{
      "needs_met": ["quiet workspace", "wifi 5/5"],
      "needs_compromised": ["Noise 2/5 instead of ideal 1/5"],
      "compromise_acceptable": true,
      "explanation": "Why this compromise works"
    }},
    "Person 2": {{...}}
  }},
  "group_trade_off_summary": "Overall explanation of how hotel serves group",
  "why_pareto_optimal": "Explanation of why no single member can be better off without hurting another"
}}

Return JSON array of 3 hotels ranked by Pareto optimality.
"""

        raw_response = llm_json_response(
            GROUP_SYNTHESIS_SYSTEM_PROMPT,
            prompt,
            model="gpt-4o-mini",
            temperature=0.5
        )

        # Parse JSON
        try:
            recommendations = json.loads(raw_response)
        except json.JSONDecodeError:
            if "```json" in raw_response:
                json_match = raw_response.split("```json")[1].split("```")[0]
                recommendations = json.loads(json_match.strip())
            elif "```" in raw_response:
                json_match = raw_response.split("```")[1].split("```")[0]
                recommendations = json.loads(json_match.strip())
            else:
                raise

        return {
            "recommendations": recommendations,
            "group_size": len(personas),
            "conflict_analysis": conflict_analysis,
            "synthesis_method": "Pareto Optimal Multi-Agent Group Synthesis"
        }

    except Exception as e:
        print(f"Error in group synthesis: {e}")
        return {
            "error": str(e),
            "recommendations": []
        }


def run_collaborative_synthesis(
    group_members: List[Dict],
    hotel_universe: Dict
) -> Dict[str, Any]:
    """
    Main orchestrator for collaborative group recommendation

    Args:
        group_members: List of dicts with 'name', 'persona', 'priorities'
        hotel_universe: Hotel data

    Returns:
        Complete group synthesis with recommendations and explanations
    """
    print(f"\n🤝 Running Collaborative Synthesis for {len(group_members)} members...")

    # Step 1: Analyze conflicts
    print("  1️⃣ Analyzing group conflicts...")
    conflict_analysis = analyze_group_conflicts(group_members, hotel_universe)

    compatibility = conflict_analysis.get('compatibility_score', 0.5)
    print(f"  ✅ Group compatibility: {compatibility*100:.0f}%")
    print(f"  📊 Found {len(conflict_analysis.get('conflicts', []))} conflicts")

    # Step 2: Generate synthesis
    print("  2️⃣ Synthesizing Pareto optimal recommendations...")
    synthesis = synthesize_group_recommendations(
        group_members,
        hotel_universe,
        conflict_analysis
    )

    if synthesis.get('recommendations'):
        print(f"  ✅ Generated {len(synthesis['recommendations'])} consensus hotels")

    return synthesis


def format_group_synthesis_summary(synthesis: Dict) -> str:
    """
    Format synthesis results for human reading

    Args:
        synthesis: Complete synthesis output

    Returns:
        Formatted string summary
    """
    if "error" in synthesis:
        return f"❌ Error: {synthesis['error']}"

    recommendations = synthesis.get('recommendations', [])
    if not recommendations:
        return "❌ No recommendations generated"

    summary = f"""
🤝 GROUP SYNTHESIS RESULTS
{'='*60}
Group Size: {synthesis['group_size']} travelers
Synthesis Method: {synthesis['synthesis_method']}

CONFLICT ANALYSIS:
Shared Preferences: {', '.join(synthesis['conflict_analysis'].get('shared_preferences', []))}
Group Compatibility: {synthesis['conflict_analysis'].get('compatibility_score', 0)*100:.0f}%
Conflicts Identified: {len(synthesis['conflict_analysis'].get('conflicts', []))}

RECOMMENDED HOTELS:
"""

    for i, rec in enumerate(recommendations, 1):
        summary += f"""
{i}. {rec.get('hotel_name', 'Unknown')} (ID: {rec.get('hotel_id', 'N/A')})
   Pareto Score: {rec.get('pareto_score', 0)*100:.0f}%

   Member Fit:
"""
        for member, fit in rec.get('member_fit', {}).items():
            needs_met = ', '.join(fit.get('needs_met', []))
            compromised = ', '.join(fit.get('needs_compromised', []))
            summary += f"""   {member}:
     ✅ Needs Met: {needs_met}
     ⚖️  Compromised: {compromised}
     {fit.get('explanation', '')}
"""

        summary += f"""
   Group Trade-off: {rec.get('group_trade_off_summary', '')}
   Why Pareto Optimal: {rec.get('why_pareto_optimal', '')}
"""

    return summary


if __name__ == "__main__":
    # Test collaborative synthesis
    print("🧪 Testing Collaborative Synthesis Agent...")
    print("=" * 60)

    # Sample group: Family of 4
    test_group = [
        {
            "name": "Parent A (Remote Worker)",
            "persona": {
                "inferred_trip_purpose": "business",
                "budget_sensitivity": "medium",
                "preferred_travel_style": ["remote-work"],
                "hotel_preferences": {
                    "noise_tolerance": "low",
                    "amenity_priorities": ["wifi", "workspace", "coffee"]
                },
                "accessibility_needs": []
            },
            "priorities": {
                "must_have": ["wifi 5/5", "quiet rooms"],
                "nice_to_have": ["pool", "gym"]
            }
        },
        {
            "name": "Parent B (Relaxation)",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "medium",
                "preferred_travel_style": ["slow travel"],
                "hotel_preferences": {
                    "noise_tolerance": "medium",
                    "amenity_priorities": ["pool", "spa", "beach"]
                }
            },
            "priorities": {
                "must_have": ["pool", "family rooms"],
                "nice_to_have": ["spa", "restaurant"]
            }
        },
        {
            "name": "Teen",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "low",
                "preferred_travel_style": ["nightlife", "adventure"],
                "hotel_preferences": {
                    "noise_tolerance": "high",
                    "amenity_priorities": ["beach", "activities"]
                }
            },
            "priorities": {
                "must_have": ["beach access", "activities"],
                "nice_to_have": ["nightlife nearby"]
            }
        }
    ]

    # Sample hotel universe (simplified)
    test_hotels = {
        "hotels": [
            {
                "id": "hotel_001",
                "name": "The Family Harbor Resort",
                "city": "Miami",
                "base_nightly_price": 220,
                "wifi_quality": 5,
                "noise_level": 2,
                "safety_score": 5,
                "amenities": ["Pool", "WiFi", "Beach Access", "Coworking", "Spa", "Kids Club"],
                "description": "Full-service family resort with quiet wing and activity center"
            },
            {
                "id": "hotel_002",
                "name": "Urban Work Loft",
                "city": "Miami",
                "base_nightly_price": 180,
                "wifi_quality": 5,
                "noise_level": 1,
                "safety_score": 5,
                "amenities": ["WiFi", "Workspace", "Coffee Bar", "Gym"],
                "description": "Ultra-quiet work-focused hotel in downtown"
            }
        ]
    }

    # Run synthesis
    result = run_collaborative_synthesis(test_group, test_hotels)

    print("\n" + format_group_synthesis_summary(result))
