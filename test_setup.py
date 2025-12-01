#!/usr/bin/env python3
"""Quick test to verify setup is working"""

import sys
sys.path.insert(0, 'backend')

try:
    from core_setup import client
    print("✅ OpenAI client initialized successfully")

    if client.api_key and len(client.api_key) > 20:
        print("✅ API Key loaded: Yes")
        print(f"   Key starts with: {client.api_key[:10]}...")
    else:
        print("❌ API Key loaded: No")
        print("   Please check your .env file")

    # Test imports
    from hotel_universe import generate_hotel_universe
    print("✅ hotel_universe module imported")

    from debate_agents import run_debate
    print("✅ debate_agents module imported")

    from persona_modeler import PersonaModeler
    print("✅ persona_modeler module imported")

    from trip_composer import compose_trip
    print("✅ trip_composer module imported")

    from meta_orchestrator import MetaOrchestrator
    print("✅ meta_orchestrator module imported")

    print("\n🎉 All modules loaded successfully!")
    print("🚀 You can now run: cd backend && python app.py")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
