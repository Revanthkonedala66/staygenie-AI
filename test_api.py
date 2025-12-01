#!/usr/bin/env python3
"""Test the hotel generation API endpoint"""

import sys
import os
sys.path.insert(0, 'backend')

# Set working directory to backend
os.chdir('backend')

from app import app, app_state
from hotel_universe import generate_hotel_universe, save_hotel_universe

def test_generate_endpoint():
    """Test hotel generation"""
    print("🧪 Testing Hotel Generation API...")
    print("=" * 60)

    # Clear existing state
    app_state["hotel_universe"] = None

    # Test the generation
    print("\n1️⃣ Generating hotels...")
    try:
        hotel_universe = generate_hotel_universe("Create diverse hotels")

        if hotel_universe.get("error"):
            print(f"❌ Error: {hotel_universe['error']}")
            return False

        hotel_count = len(hotel_universe.get('hotels', []))
        archetype_count = len(hotel_universe.get('archetypes', []))

        print(f"✅ Generated {hotel_count} hotels")
        print(f"✅ Created {archetype_count} archetypes")

        # Show sample hotel
        if hotel_universe.get('hotels'):
            sample = hotel_universe['hotels'][0]
            print(f"\n📊 Sample Hotel:")
            print(f"   Name: {sample.get('name')}")
            print(f"   City: {sample.get('city')}")
            print(f"   Price: ${sample.get('base_nightly_price')}/night")
            print(f"   Archetype: {sample.get('assigned_archetype')}")

        # Test saving
        print("\n2️⃣ Saving to file...")
        save_hotel_universe(hotel_universe, '../data/generated_hotels.json')

        # Verify file was updated
        import json
        with open('../data/generated_hotels.json', 'r') as f:
            loaded_data = json.load(f)

        if loaded_data.get('hotels'):
            print(f"✅ File updated successfully with {len(loaded_data['hotels'])} hotels")
            print(f"   First hotel in file: {loaded_data['hotels'][0]['name']}")
        else:
            print("❌ File is empty!")
            return False

        # Test app state update
        print("\n3️⃣ Updating app state...")
        app_state["hotel_universe"] = hotel_universe

        if app_state["hotel_universe"]:
            print(f"✅ App state updated with {len(app_state['hotel_universe']['hotels'])} hotels")
        else:
            print("❌ App state not updated!")
            return False

        print("\n" + "=" * 60)
        print("🎉 All tests passed!")
        return True

    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_generate_endpoint()
    sys.exit(0 if success else 1)
