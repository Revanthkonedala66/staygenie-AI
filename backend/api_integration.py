"""
StayGenie-AI Hotel API Integration
Integrates with Xotelo API for real-world hotel data
"""

import requests
import json
from typing import List, Dict, Tuple, Optional
from core_setup import llm_json_response
import random


# Xotelo API Base URL (RapidAPI hosted)
XOTELO_API_URL = "https://xotelo-booking.p.rapidapi.com"


def fetch_xotelo_hotels(city: str, max_results: int = 5) -> List[Dict]:
    """
    Fetch hotels from Xotelo API

    Args:
        city: City name (e.g., "Miami", "New York")
        max_results: Maximum number of hotels to fetch

    Returns:
        List of raw hotel data from API
    """
    print(f"\n📡 Fetching hotels from Xotelo API for {city}...")

    try:
        # Note: Xotelo API via RapidAPI requires API key
        # For now, we'll simulate the API response structure based on documentation
        # In production, you would use:
        # headers = {
        #     "X-RapidAPI-Key": os.getenv("RAPIDAPI_KEY"),
        #     "X-RapidAPI-Host": "xotelo-booking.p.rapidapi.com"
        # }
        # response = requests.get(f"{XOTELO_API_URL}/search", params={...}, headers=headers)

        # TEMPORARY: Simulate API response for development
        print("⚠️  Using simulated Xotelo data (add RapidAPI key for real data)")

        simulated_hotels = _simulate_xotelo_response(city, max_results)
        print(f"✅ Fetched {len(simulated_hotels)} hotels from Xotelo")

        return simulated_hotels

    except requests.exceptions.RequestException as e:
        print(f"❌ Xotelo API error: {e}")
        return []
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return []


def _simulate_xotelo_response(city: str, count: int) -> List[Dict]:
    """
    Simulate Xotelo API response based on their documented schema
    REMOVE THIS IN PRODUCTION - replace with real API calls
    """
    # Sample real hotel names for different cities
    hotel_names = {
        "Miami": [
            "Fontainebleau Miami Beach",
            "The Setai Miami Beach",
            "Eden Roc Miami Beach",
            "1 Hotel South Beach",
            "W South Beach"
        ],
        "New York": [
            "The Plaza Hotel",
            "The St. Regis New York",
            "The Peninsula New York",
            "The Carlyle",
            "Park Hyatt New York"
        ],
        "Los Angeles": [
            "The Beverly Hills Hotel",
            "Shutters on the Beach",
            "Hotel Bel-Air",
            "The Ritz-Carlton Los Angeles",
            "Waldorf Astoria Beverly Hills"
        ],
        "Chicago": [
            "The Peninsula Chicago",
            "Four Seasons Hotel Chicago",
            "The Langham Chicago",
            "Trump International Hotel Chicago",
            "Park Hyatt Chicago"
        ]
    }

    # Get hotels for city or use Miami as default
    city_hotels = hotel_names.get(city, hotel_names["Miami"])

    simulated_data = []
    for i in range(min(count, len(city_hotels))):
        hotel_name = city_hotels[i]
        simulated_data.append({
            "name": hotel_name,
            "key": f"xotelo_{city.lower()}_{i+1}",
            "review_summary": {
                "rating": round(random.uniform(3.5, 5.0), 1),
                "count": random.randint(200, 2000)
            },
            "price_min": random.randint(120, 300),
            "price_max": random.randint(300, 600),
            "amenities": random.sample([
                "WiFi", "Pool", "Gym", "Spa", "Restaurant", "Bar",
                "Parking", "Beach Access", "Room Service", "Concierge"
            ], k=random.randint(4, 7)),
            "mentions": random.sample([
                "Luxury", "Modern", "Elegant", "Charming", "Historic",
                "Trendy", "Family-Friendly", "Business-Friendly"
            ], k=random.randint(2, 4)),
            "latitude": 25.7617 + random.uniform(-0.5, 0.5),
            "longitude": -80.1918 + random.uniform(-0.5, 0.5),
            "images": [
                f"https://example.com/hotel_{i+1}_img1.jpg",
                f"https://example.com/hotel_{i+1}_img2.jpg"
            ]
        })

    return simulated_data


def normalize_xotelo_response(raw_hotel: Dict, city: str) -> Dict:
    """
    Convert Xotelo API format to StayGenie schema

    Args:
        raw_hotel: Raw hotel data from Xotelo API
        city: City name for the hotel

    Returns:
        Hotel in StayGenie format (missing custom fields)
    """
    # Extract base price (use midpoint of range)
    price_min = raw_hotel.get('price_min', 150)
    price_max = raw_hotel.get('price_max', 300)
    base_price = (price_min + price_max) // 2

    # Extract reviews (use rating and review count)
    review_summary = raw_hotel.get('review_summary', {})
    rating = review_summary.get('rating', 4.0)
    review_count = review_summary.get('count', 100)

    # Generate synthetic reviews based on rating and mentions
    mentions = raw_hotel.get('mentions', ['Nice hotel'])
    reviews = _generate_reviews_from_rating(rating, mentions, review_count)

    # Calculate distance to center (use lat/long if available, else random)
    distance = round(random.uniform(0.5, 10.0), 1)

    # Normalize amenities
    amenities = raw_hotel.get('amenities', ['WiFi', 'Pool'])

    # Create normalized hotel object
    normalized = {
        "id": f"api_{raw_hotel.get('key', 'unknown')}",
        "name": raw_hotel.get('name', 'Unknown Hotel'),
        "city": city,
        "base_nightly_price": base_price,
        "amenities": amenities,
        "distance_to_center_km": distance,
        "description": _generate_description(raw_hotel, city),
        "reviews": reviews,
        "source": "xotelo",
        "api_rating": rating,
        "api_review_count": review_count,
        "api_original": raw_hotel  # Preserve original data
        # Note: wifi_quality, noise_level, safety_score, assigned_archetype
        # will be added by estimate_custom_fields() and assign_archetype()
    }

    return normalized


def _generate_reviews_from_rating(rating: float, mentions: List[str], count: int) -> List[str]:
    """Generate realistic review snippets based on rating and mentions"""
    positive_templates = [
        f"Excellent stay! The hotel was {mentions[0].lower()} and {mentions[1].lower() if len(mentions) > 1 else 'comfortable'}.",
        f"Highly recommend! {mentions[0]} property with great service.",
        "Loved our experience here. Would definitely return!"
    ]

    neutral_templates = [
        f"Good hotel overall. The {mentions[0].lower()} atmosphere was nice.",
        "Decent stay for the price. No major complaints.",
        f"As expected. {mentions[0]} but could use some updates."
    ]

    negative_templates = [
        "Not worth the price. Expected better quality.",
        "Disappointed with the service and cleanliness.",
        f"The {mentions[0].lower()} vibe was oversold. Just average."
    ]

    if rating >= 4.5:
        return random.sample(positive_templates, k=min(3, len(positive_templates)))
    elif rating >= 3.5:
        return random.sample(neutral_templates, k=min(3, len(neutral_templates)))
    else:
        return random.sample(negative_templates, k=min(3, len(negative_templates)))


def _generate_description(raw_hotel: Dict, city: str) -> str:
    """Generate hotel description from API data"""
    name = raw_hotel.get('name', 'This hotel')
    mentions = raw_hotel.get('mentions', ['modern'])
    amenities = raw_hotel.get('amenities', ['WiFi', 'Pool'])

    mention_str = ' and '.join(mentions[:2]).lower()
    amenity_str = ', '.join(amenities[:3])

    return (f"{name} is a {mention_str} property located in {city}. "
            f"Features include {amenity_str}. "
            f"Perfect for travelers seeking quality accommodations.")


def estimate_custom_fields(hotel_data: Dict) -> Dict:
    """
    Use LLM to estimate wifi_quality, noise_level, safety_score

    Args:
        hotel_data: Normalized hotel data

    Returns:
        Dict with custom field estimates
    """
    try:
        print(f"   🤖 Estimating custom fields for {hotel_data['name']}...")

        # Prepare prompt for LLM
        prompt = f"""
Analyze this hotel and estimate these custom attributes on a 1-5 scale:

Hotel Data:
- Name: {hotel_data['name']}
- City: {hotel_data.get('city', 'Unknown')}
- API Rating: {hotel_data.get('api_rating', 4.0)}/5 ({hotel_data.get('api_review_count', 0)} reviews)
- Price: ${hotel_data['base_nightly_price']}/night
- Amenities: {', '.join(hotel_data['amenities'])}
- Description: {hotel_data.get('description', 'N/A')}

Estimate (use common sense and hotel industry standards):
1. wifi_quality (1=poor, 5=excellent) - Based on hotel type, amenities, price point
2. noise_level (1=very quiet, 5=very loud) - Based on location type, hotel style
3. safety_score (1=unsafe, 5=very safe) - Based on rating, hotel quality, price

Return ONLY valid JSON in this exact format:
{{
  "wifi_quality": 4,
  "noise_level": 2,
  "safety_score": 5,
  "reasoning": "Brief explanation"
}}
"""

        response = llm_json_response(
            system_prompt="You are a hotel data analyst who estimates hotel attributes accurately.",
            user_prompt=prompt,
            model="gpt-4o-mini",
            temperature=0.3  # Low temperature for consistency
        )

        # Parse JSON response
        try:
            estimates = json.loads(response)
        except json.JSONDecodeError:
            # Try to extract JSON from markdown code blocks
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
                estimates = json.loads(json_str)
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0].strip()
                estimates = json.loads(json_str)
            else:
                raise ValueError("Could not parse LLM response as JSON")

        # Validate estimates are in range
        wifi = max(1, min(5, estimates.get('wifi_quality', 3)))
        noise = max(1, min(5, estimates.get('noise_level', 3)))
        safety = max(1, min(5, estimates.get('safety_score', 4)))

        print(f"      WiFi: {wifi}/5, Noise: {noise}/5, Safety: {safety}/5")

        return {
            "wifi_quality": wifi,
            "noise_level": noise,
            "safety_score": safety,
            "estimation_reasoning": estimates.get('reasoning', 'LLM estimated')
        }

    except Exception as e:
        print(f"   ⚠️  LLM estimation failed: {e}. Using heuristics...")
        return _heuristic_estimation(hotel_data)


def _heuristic_estimation(hotel_data: Dict) -> Dict:
    """Fallback heuristic-based estimation"""
    amenities = [a.lower() for a in hotel_data.get('amenities', [])]
    price = hotel_data.get('base_nightly_price', 150)
    rating = hotel_data.get('api_rating', 4.0)

    # WiFi Quality
    if "wifi" in amenities or "free wifi" in amenities:
        wifi_quality = 5 if price > 200 else 4
    else:
        wifi_quality = 3

    # Noise Level (assume luxury = quieter)
    if price > 300:
        noise_level = 2  # Luxury hotels tend to be quieter
    elif price < 150:
        noise_level = 3  # Budget hotels may have more noise
    else:
        noise_level = 3

    # Safety Score (correlate with rating)
    if rating >= 4.5:
        safety_score = 5
    elif rating >= 4.0:
        safety_score = 4
    elif rating >= 3.5:
        safety_score = 3
    else:
        safety_score = 3

    return {
        "wifi_quality": wifi_quality,
        "noise_level": noise_level,
        "safety_score": safety_score,
        "estimation_reasoning": "Heuristic-based estimation"
    }


def assign_archetype(hotel: Dict, archetypes: List[Dict]) -> Tuple[str, str]:
    """
    Use LLM to assign hotel to best-matching archetype

    Args:
        hotel: Normalized hotel with custom fields
        archetypes: List of available archetypes

    Returns:
        (archetype_id, reasoning) tuple
    """
    try:
        print(f"   🎯 Assigning archetype for {hotel['name']}...")

        # Prepare archetypes summary
        archetype_summary = "\n".join([
            f"- {a['id']}: {a['name']} - {a['description'][:80]}..."
            for a in archetypes
        ])

        prompt = f"""
Assign this hotel to ONE archetype based on its characteristics:

Hotel:
- Name: {hotel['name']}
- Price: ${hotel['base_nightly_price']}/night
- Amenities: {', '.join(hotel['amenities'])}
- WiFi Quality: {hotel['wifi_quality']}/5
- Noise Level: {hotel['noise_level']}/5
- Safety Score: {hotel['safety_score']}/5
- Description: {hotel.get('description', 'N/A')}

Available Archetypes:
{archetype_summary}

Choose the SINGLE best match. Return ONLY valid JSON:
{{
  "assigned_archetype": "archetype_id_here",
  "archetype_reasoning": "Brief explanation of why this archetype fits",
  "confidence": 0.85
}}
"""

        response = llm_json_response(
            system_prompt="You are a hotel categorization expert.",
            user_prompt=prompt,
            model="gpt-4o-mini",
            temperature=0.2  # Very low for consistency
        )

        # Parse JSON
        try:
            result = json.loads(response)
        except json.JSONDecodeError:
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0].strip()
                result = json.loads(json_str)
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0].strip()
                result = json.loads(json_str)
            else:
                raise ValueError("Could not parse LLM response")

        archetype_id = result.get('assigned_archetype', 'budget_urban_explorer')
        reasoning = result.get('archetype_reasoning', 'LLM assigned')
        confidence = result.get('confidence', 0.5)

        # Validate archetype exists
        valid_ids = [a['id'] for a in archetypes]
        if archetype_id not in valid_ids:
            print(f"   ⚠️  Invalid archetype {archetype_id}, using budget_urban_explorer")
            archetype_id = 'budget_urban_explorer'

        # If confidence is low, use catch-all
        if confidence < 0.6:
            print(f"   ⚠️  Low confidence ({confidence}), using catch-all archetype")
            archetype_id = 'budget_urban_explorer'
            reasoning = f"Low confidence assignment ({confidence}). {reasoning}"

        print(f"      Assigned: {archetype_id} (confidence: {confidence})")

        return archetype_id, reasoning

    except Exception as e:
        print(f"   ⚠️  Archetype assignment failed: {e}. Using default...")
        return 'budget_urban_explorer', f'Default assignment due to error: {str(e)}'


def enrich_api_hotel(raw_hotel: Dict, city: str, archetypes: List[Dict]) -> Dict:
    """
    Full enrichment pipeline: normalize → estimate → assign archetype

    Args:
        raw_hotel: Raw hotel data from API
        city: City name
        archetypes: List of available archetypes

    Returns:
        Fully enriched hotel ready for StayGenie system
    """
    print(f"\n🏨 Enriching hotel: {raw_hotel.get('name', 'Unknown')}...")

    # Step 1: Normalize to StayGenie format
    hotel = normalize_xotelo_response(raw_hotel, city)

    # Step 2: Estimate custom fields
    custom_fields = estimate_custom_fields(hotel)
    hotel.update(custom_fields)

    # Step 3: Assign archetype
    archetype_id, reasoning = assign_archetype(hotel, archetypes)
    hotel['assigned_archetype'] = archetype_id
    hotel['archetype_reasoning'] = reasoning

    print(f"✅ Enrichment complete for {hotel['name']}")

    return hotel


if __name__ == "__main__":
    # Test the API integration
    print("=" * 60)
    print("🧪 Testing Xotelo API Integration")
    print("=" * 60)

    # Test 1: Fetch hotels
    raw_hotels = fetch_xotelo_hotels("Miami", max_results=2)
    print(f"\n✅ Fetched {len(raw_hotels)} raw hotels")

    # Test 2: Normalize
    if raw_hotels:
        normalized = normalize_xotelo_response(raw_hotels[0], "Miami")
        print(f"\n✅ Normalized hotel: {normalized['name']}")
        print(f"   Price: ${normalized['base_nightly_price']}/night")
        print(f"   Amenities: {', '.join(normalized['amenities'])}")

    # Test 3: Estimate custom fields
    if raw_hotels:
        estimates = estimate_custom_fields(normalized)
        print(f"\n✅ Estimated custom fields:")
        print(f"   WiFi Quality: {estimates['wifi_quality']}/5")
        print(f"   Noise Level: {estimates['noise_level']}/5")
        print(f"   Safety Score: {estimates['safety_score']}/5")

    print("\n" + "=" * 60)
    print("✅ API Integration Tests Complete!")
    print("=" * 60)
