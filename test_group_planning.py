#!/usr/bin/env python3
"""
Test script for Group Planning Feature (Collaborative Synthesis)
Tests end-to-end functionality with real LLM calls
"""

import sys
import os
import json

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from collaborative_synthesis import (
    run_collaborative_synthesis,
    format_group_synthesis_summary,
    analyze_group_conflicts,
    synthesize_group_recommendations
)
from hotel_universe import load_hotel_universe


def load_test_hotels():
    """Load generated hotels from data file"""
    print("📂 Loading hotel universe...")
    hotels = load_hotel_universe('data/generated_hotels.json')

    if not hotels or not hotels.get('hotels'):
        print("❌ No hotels found. Please generate hotels first.")
        sys.exit(1)

    print(f"✅ Loaded {len(hotels['hotels'])} hotels")
    return hotels


def test_case_1_family_of_4():
    """Test Case 1: Family of 4 with highly conflicting preferences"""
    print("\n" + "="*80)
    print("TEST CASE 1: Family of 4 - Highly Conflicting Preferences")
    print("="*80)

    group_members = [
        {
            "name": "Parent A - Remote Worker",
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
            "preferences": "Quiet room with WiFi 5/5, dedicated workspace, no distractions during work hours",
            "priorities": {
                "must_have": ["wifi 5/5", "quiet rooms (noise ≤1)"],
                "nice_to_have": ["pool", "gym"]
            }
        },
        {
            "name": "Parent B - Relaxation",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "medium",
                "preferred_travel_style": ["slow travel"],
                "hotel_preferences": {
                    "noise_tolerance": "medium",
                    "amenity_priorities": ["pool", "spa", "beach"]
                }
            },
            "preferences": "Pool, spa access, beach within walking distance, family-friendly rooms",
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
                    "amenity_priorities": ["beach", "activities", "social"]
                }
            },
            "preferences": "Beach access, activities, nightlife nearby, social atmosphere",
            "priorities": {
                "must_have": ["beach access", "activities"],
                "nice_to_have": ["nightlife nearby", "teen club"]
            }
        },
        {
            "name": "Grandparent",
            "persona": {
                "inferred_trip_purpose": "family",
                "budget_sensitivity": "medium",
                "preferred_travel_style": ["family-friendly"],
                "hotel_preferences": {
                    "noise_tolerance": "low",
                    "amenity_priorities": ["accessibility", "comfort"]
                },
                "accessibility_needs": ["elevator", "ground floor", "wheelchair accessible"]
            },
            "preferences": "Ground floor room, elevator, wheelchair accessible, medical facilities nearby",
            "priorities": {
                "must_have": ["elevator", "ground floor option", "wheelchair accessible"],
                "nice_to_have": ["medical facilities nearby"]
            }
        }
    ]

    print(f"\n👥 Group Size: {len(group_members)}")
    for i, member in enumerate(group_members, 1):
        print(f"   {i}. {member['name']}")
        print(f"      Purpose: {member['persona'].get('inferred_trip_purpose')}")
        print(f"      Must-Have: {', '.join(member['priorities']['must_have'])}")

    return group_members


def test_case_2_couple():
    """Test Case 2: Couple with moderate conflicts"""
    print("\n" + "="*80)
    print("TEST CASE 2: Romantic Couple - Moderate Conflicts")
    print("="*80)

    group_members = [
        {
            "name": "Partner A - Adventure Seeker",
            "persona": {
                "inferred_trip_purpose": "romantic",
                "budget_sensitivity": "high",
                "preferred_travel_style": ["adventure"],
                "hotel_preferences": {
                    "noise_tolerance": "medium",
                    "amenity_priorities": ["activities", "beach", "nightlife"]
                }
            },
            "preferences": "Beach access, water sports, nightlife, active vacation",
            "priorities": {
                "must_have": ["beach", "activities"],
                "nice_to_have": ["nightlife", "gym"]
            }
        },
        {
            "name": "Partner B - Luxury Relaxation",
            "persona": {
                "inferred_trip_purpose": "romantic",
                "budget_sensitivity": "low",
                "preferred_travel_style": ["luxury"],
                "hotel_preferences": {
                    "noise_tolerance": "low",
                    "amenity_priorities": ["spa", "fine dining", "quiet"]
                }
            },
            "preferences": "Spa, quiet atmosphere, fine dining, romantic ambiance",
            "priorities": {
                "must_have": ["spa", "quiet rooms"],
                "nice_to_have": ["fine dining", "ocean view"]
            }
        }
    ]

    print(f"\n👥 Group Size: {len(group_members)}")
    for i, member in enumerate(group_members, 1):
        print(f"   {i}. {member['name']}")
        print(f"      Purpose: {member['persona'].get('inferred_trip_purpose')}")
        print(f"      Must-Have: {', '.join(member['priorities']['must_have'])}")

    return group_members


def test_case_3_friends():
    """Test Case 3: Friends group with similar preferences"""
    print("\n" + "="*80)
    print("TEST CASE 3: Friends Group - Similar Preferences (High Compatibility)")
    print("="*80)

    group_members = [
        {
            "name": "Friend 1",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "high",
                "preferred_travel_style": ["nightlife", "adventure"],
                "hotel_preferences": {
                    "noise_tolerance": "high",
                    "amenity_priorities": ["beach", "bar", "social"]
                }
            },
            "preferences": "Beach, nightlife, social atmosphere, budget-friendly",
            "priorities": {
                "must_have": ["beach", "affordable pricing"],
                "nice_to_have": ["bar", "nightlife"]
            }
        },
        {
            "name": "Friend 2",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "high",
                "preferred_travel_style": ["nightlife", "beach"],
                "hotel_preferences": {
                    "noise_tolerance": "high",
                    "amenity_priorities": ["beach", "pool", "social"]
                }
            },
            "preferences": "Beach access, pool, party atmosphere, affordable",
            "priorities": {
                "must_have": ["beach", "pool"],
                "nice_to_have": ["social atmosphere"]
            }
        },
        {
            "name": "Friend 3",
            "persona": {
                "inferred_trip_purpose": "leisure",
                "budget_sensitivity": "high",
                "preferred_travel_style": ["adventure", "beach"],
                "hotel_preferences": {
                    "noise_tolerance": "medium",
                    "amenity_priorities": ["beach", "activities", "wifi"]
                }
            },
            "preferences": "Beach, water sports, WiFi for photos, affordable",
            "priorities": {
                "must_have": ["beach", "wifi"],
                "nice_to_have": ["water sports"]
            }
        }
    ]

    print(f"\n👥 Group Size: {len(group_members)}")
    for i, member in enumerate(group_members, 1):
        print(f"   {i}. {member['name']}")
        print(f"      Purpose: {member['persona'].get('inferred_trip_purpose')}")
        print(f"      Must-Have: {', '.join(member['priorities']['must_have'])}")

    return group_members


def run_synthesis_test(group_members, hotel_universe):
    """Run collaborative synthesis and display results"""
    print("\n🤖 Running Collaborative Synthesis Agent...")
    print("-" * 80)

    # Run synthesis
    result = run_collaborative_synthesis(group_members, hotel_universe)

    # Check for errors
    if "error" in result:
        print(f"❌ Synthesis Error: {result['error']}")
        return False

    # Display results
    print("\n" + "="*80)
    print("SYNTHESIS RESULTS")
    print("="*80)

    # Conflict Analysis
    conflict_analysis = result.get('conflict_analysis', {})
    print(f"\n📊 CONFLICT ANALYSIS:")
    print(f"   Compatibility Score: {conflict_analysis.get('compatibility_score', 0)*100:.0f}%")
    print(f"   Shared Preferences: {', '.join(conflict_analysis.get('shared_preferences', []))}")
    print(f"   Conflicts Identified: {len(conflict_analysis.get('conflicts', []))}")

    for i, conflict in enumerate(conflict_analysis.get('conflicts', []), 1):
        print(f"\n   Conflict {i} [{conflict.get('type', 'unknown')}]:")
        print(f"      Members: {', '.join(conflict.get('members', []))}")
        print(f"      Issue: {conflict.get('issue', 'N/A')}")
        if conflict.get('potential_solutions'):
            print(f"      Solutions: {', '.join(conflict.get('potential_solutions', []))}")

    # Recommendations
    recommendations = result.get('recommendations', [])
    print(f"\n🏨 CONSENSUS HOTELS ({len(recommendations)} recommendations):\n")

    for i, rec in enumerate(recommendations, 1):
        print("=" * 80)
        print(f"HOTEL {i}: {rec.get('hotel_name', 'Unknown')}")
        print(f"ID: {rec.get('hotel_id', 'N/A')}")
        print(f"Pareto Score: {rec.get('pareto_score', 0)*100:.0f}%")
        print("=" * 80)

        print(f"\n📝 Group Trade-off Summary:")
        print(f"   {rec.get('group_trade_off_summary', 'N/A')}")

        print(f"\n🎯 Why Pareto Optimal:")
        print(f"   {rec.get('why_pareto_optimal', 'N/A')}")

        print(f"\n👥 Member-Specific Fit:")
        for member_name, fit in rec.get('member_fit', {}).items():
            print(f"\n   {member_name}:")
            print(f"      ✅ Needs Met: {', '.join(fit.get('needs_met', []))}")
            compromised = fit.get('needs_compromised', [])
            if compromised:
                print(f"      ⚖️  Compromised: {', '.join(compromised)}")
            print(f"      💡 Explanation: {fit.get('explanation', 'N/A')}")
            print(f"      ✓ Acceptable: {'Yes' if fit.get('compromise_acceptable', True) else 'No'}")

        print()

    return True


def main():
    """Run all test cases"""
    print("\n" + "="*80)
    print("🧪 GROUP PLANNING FEATURE - END-TO-END TESTING")
    print("="*80)
    print("Testing Collaborative Preference Synthesis with real LLM calls")
    print("="*80)

    # Load hotels
    hotel_universe = load_test_hotels()

    # Test Case 1: Family of 4 (Highly Conflicting)
    group1 = test_case_1_family_of_4()
    success1 = run_synthesis_test(group1, hotel_universe)

    # Test Case 2: Couple (Moderate Conflicts)
    group2 = test_case_2_couple()
    success2 = run_synthesis_test(group2, hotel_universe)

    # Test Case 3: Friends (High Compatibility)
    group3 = test_case_3_friends()
    success3 = run_synthesis_test(group3, hotel_universe)

    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    print(f"Test Case 1 (Family of 4): {'✅ PASSED' if success1 else '❌ FAILED'}")
    print(f"Test Case 2 (Couple): {'✅ PASSED' if success2 else '❌ FAILED'}")
    print(f"Test Case 3 (Friends): {'✅ PASSED' if success3 else '❌ FAILED'}")

    if success1 and success2 and success3:
        print("\n🎉 ALL TESTS PASSED - Group Planning Feature is Working!")
    else:
        print("\n⚠️  Some tests failed - Review errors above")

    print("="*80)


if __name__ == "__main__":
    main()
