"""
StayGenie-AI Trip Composer
Generates day-by-day itineraries using GenAI
"""

import json
from typing import Dict, Any
from core_setup import llm_json_response

TRIP_COMPOSER_SYSTEM_PROMPT = """
You are a Trip Composition Agent for StayGenie-AI.

Your role:
- Generate a detailed day-by-day itinerary for a hotel stay
- Consider hotel location, amenities, and user persona
- Create realistic, personalized activities
- Balance relaxation, exploration, dining, and hotel amenities

For each day, provide:
{
  "day": 1,
  "theme": "Arrival & Settling In",
  "morning": {
    "time": "9:00 AM - 12:00 PM",
    "activity": "Check-in and explore hotel amenities",
    "details": "Specific description with hotel features",
    "why": "Reasoning based on user persona"
  },
  "afternoon": {
    "time": "12:00 PM - 5:00 PM",
    "activity": "...",
    "details": "...",
    "why": "..."
  },
  "evening": {
    "time": "5:00 PM - 10:00 PM",
    "activity": "...",
    "details": "...",
    "why": "..."
  },
  "dining_recommendations": ["breakfast spot", "lunch spot", "dinner spot"],
  "pro_tips": ["Local insider tip", "Money-saving hack"]
}

Return ONLY valid JSON with array of day objects.
"""

def generate_nearby_attractions(city: str, user_persona: Dict) -> Dict[str, Any]:
    """
    Generate nearby attractions and places to visit

    Args:
        city: City name
        user_persona: User preferences

    Returns:
        Dictionary with attractions organized by category
    """
    try:
        attraction_prompt = f"""
Generate a list of nearby attractions and places to visit in {city}, Florida.

User preferences: {json.dumps(user_persona.get('preferred_travel_style', []))}
Trip purpose: {user_persona.get('inferred_trip_purpose', 'leisure')}

Return JSON with categories:
{{
  "top_attractions": [
    {{"name": "Attraction name", "description": "Brief description", "distance": "X km", "category": "museum/beach/park/etc"}}
  ],
  "restaurants": [
    {{"name": "Restaurant name", "cuisine": "Type", "price_range": "$-$$$"}}
  ],
  "activities": [
    {{"name": "Activity name", "description": "What to do", "duration": "X hours"}}
  ],
  "map_center": {{"lat": 25.7617, "lng": -80.1918}}
}}

Focus on {city}-specific attractions. Return ONLY valid JSON.
"""

        raw_response = llm_json_response(
            "You are a local travel guide expert. Generate authentic local recommendations in JSON format.",
            attraction_prompt,
            model="gpt-4o-mini",
            temperature=0.6
        )

        # Parse JSON with fallback
        try:
            attractions = json.loads(raw_response)
        except json.JSONDecodeError:
            if "```json" in raw_response:
                json_match = raw_response.split("```json")[1].split("```")[0]
                attractions = json.loads(json_match.strip())
            elif "```" in raw_response:
                json_match = raw_response.split("```")[1].split("```")[0]
                attractions = json.loads(json_match.strip())
            else:
                raise

        return attractions

    except Exception as e:
        print(f"Error generating attractions: {e}")
        # Return default structure
        return {
            "top_attractions": [],
            "restaurants": [],
            "activities": [],
            "map_center": {"lat": 25.7617, "lng": -80.1918}
        }


def compose_trip(hotel: Dict, user_persona: Dict, trip_info: Dict, num_days: int = 3) -> Dict[str, Any]:
    """
    Generate personalized trip itinerary

    Args:
        hotel: Selected hotel data
        user_persona: User's travel persona
        trip_info: Additional trip context (dates, group size, etc.)
        num_days: Number of days for itinerary

    Returns:
        Complete itinerary with day-by-day plans
    """
    try:
        user_prompt = f"""
        Generate a {num_days}-day personalized itinerary for this traveler.

        Hotel Details:
        {json.dumps(hotel, indent=2)}

        User Persona:
        {json.dumps(user_persona, indent=2)}

        Trip Context:
        {json.dumps(trip_info, indent=2)}

        Create activities that:
        1. Leverage the hotel's specific amenities and location
        2. Match the user's travel style and preferences
        3. Respect their budget sensitivity
        4. Consider accessibility needs if any
        5. Align with inferred trip purpose

        Make each day feel authentic and achievable, not overly ambitious.
        Include specific restaurant/cafe names in the hotel's city.
        """

        raw_response = llm_json_response(
            TRIP_COMPOSER_SYSTEM_PROMPT,
            user_prompt,
            model="gpt-4o-mini",
            temperature=0.7
        )

        print(f"Raw itinerary response: {raw_response[:200]}...")

        # Try to parse JSON
        try:
            itinerary_days = json.loads(raw_response)
        except json.JSONDecodeError:
            # If response is wrapped in markdown, extract JSON
            if "```json" in raw_response:
                json_match = raw_response.split("```json")[1].split("```")[0]
                itinerary_days = json.loads(json_match.strip())
            elif "```" in raw_response:
                json_match = raw_response.split("```")[1].split("```")[0]
                itinerary_days = json.loads(json_match.strip())
            else:
                raise

        # Generate nearby attractions for the city
        nearby_attractions = generate_nearby_attractions(hotel.get("city", "Unknown"), user_persona)

        return {
            "hotel_name": hotel.get("name", "Unknown Hotel"),
            "hotel_id": hotel.get("id"),
            "city": hotel.get("city", "Unknown"),
            "total_days": num_days,
            "itinerary": itinerary_days,
            "nearby_attractions": nearby_attractions,
            "personalization_summary": f"Itinerary tailored for {user_persona.get('inferred_trip_purpose', 'leisure')} travel with {user_persona.get('budget_sensitivity', 'medium')} budget sensitivity",
            "generation_method": "AI Trip Composer - Fully generated by LLM based on hotel + persona"
        }

    except Exception as e:
        print(f"Error composing trip: {e}")
        return {
            "error": str(e),
            "hotel_name": hotel.get("name", "Unknown"),
            "itinerary": []
        }


def get_itinerary_summary(itinerary: Dict) -> str:
    """
    Get human-readable itinerary summary

    Args:
        itinerary: Complete itinerary dictionary

    Returns:
        Formatted summary string
    """
    if "error" in itinerary:
        return f"❌ Error generating itinerary: {itinerary['error']}"

    summary = f"""
    🗓️ {itinerary['total_days']}-Day Itinerary for {itinerary['hotel_name']}
    📍 Location: {itinerary['city']}
    ✨ {itinerary['personalization_summary']}

    """

    for day_data in itinerary.get('itinerary', []):
        day_num = day_data.get('day', '?')
        theme = day_data.get('theme', 'Day Activities')
        summary += f"\n📅 Day {day_num}: {theme}\n"

        morning = day_data.get('morning', {})
        if morning:
            summary += f"   🌅 {morning.get('time', 'Morning')}: {morning.get('activity', 'TBD')}\n"

        afternoon = day_data.get('afternoon', {})
        if afternoon:
            summary += f"   ☀️ {afternoon.get('time', 'Afternoon')}: {afternoon.get('activity', 'TBD')}\n"

        evening = day_data.get('evening', {})
        if evening:
            summary += f"   🌙 {evening.get('time', 'Evening')}: {evening.get('activity', 'TBD')}\n"

    return summary.strip()


if __name__ == "__main__":
    # Test trip composer
    sample_hotel = {
        "id": "hotel_001",
        "name": "The Chromatic Loft",
        "city": "Miami",
        "base_nightly_price": 180,
        "amenities": ["High-Speed WiFi", "Rooftop Pool", "Art Gallery", "Coffee Bar", "Coworking Space"],
        "distance_to_center_km": 2.5,
        "description": "An art-deco boutique hotel in Wynwood Arts District"
    }

    sample_persona = {
        "inferred_trip_purpose": "leisure",
        "budget_sensitivity": "medium",
        "preferred_travel_style": ["slow travel", "art & culture"],
        "hotel_preferences": {
            "amenity_priorities": ["wifi", "pool", "coffee"]
        }
    }

    print("🎨 Testing Trip Composer...")
    print("=" * 60)

    itinerary = compose_trip(sample_hotel, sample_persona, {"group_size": 2}, 3)

    if itinerary.get("itinerary"):
        print("✅ Successfully generated itinerary")
        print(get_itinerary_summary(itinerary))
    else:
        print("❌ Failed to generate itinerary")
