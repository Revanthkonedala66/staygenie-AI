"""
StayGenie-AI Meta-Orchestrator
LLM decides which processing pipeline to use
"""

import json
from typing import Dict, Any
from core_setup import llm_json_response

META_ORCHESTRATOR_SYSTEM_PROMPT = """
You are the Meta-Orchestrator for StayGenie-AI, a GenAI-first travel assistant.

Your role:
Analyze user queries and decide which AI subsystems to activate.

Available subsystems:
1. "debate_mode" - Multi-agent debate for hotel recommendations
2. "quick_answer" - Simple factual response
3. "persona_update" - Focus on learning user preferences
4. "itinerary_generation" - Create trip plans
5. "comparison_mode" - Deep comparison of specific hotels

For each query, return JSON:
{
  "primary_mode": "debate_mode|quick_answer|persona_update|itinerary_generation|comparison_mode",
  "confidence": 0.0-1.0,
  "reasoning": "Why this mode was chosen",
  "enable_debate": true|false,
  "enable_persona_evolution": true|false,
  "enable_trip_composer": true|false,
  "suggested_temperature": 0.3-0.9,
  "query_complexity": "simple|moderate|complex"
}

Examples:
- "Find me a quiet hotel for remote work" → debate_mode (complex recommendation)
- "What's the WiFi like at Hotel X?" → quick_answer (factual query)
- "I prefer hotels with pools" → persona_update (preference statement)
- "Plan my 3-day trip" → itinerary_generation (trip planning)
- "Compare Hotel A vs Hotel B" → comparison_mode (specific comparison)

Return ONLY valid JSON.
"""

class MetaOrchestrator:
    """Decides which AI subsystems to activate based on query"""

    def __init__(self):
        self.routing_history = []

    def decide_routing(self, user_query: str, user_persona: Dict) -> Dict[str, Any]:
        """
        Analyze query and decide processing mode

        Args:
            user_query: User's input query
            user_persona: Current user persona

        Returns:
            Routing decision dictionary
        """
        try:
            content = {
                "user_query": user_query,
                "user_persona_summary": {
                    "trip_purpose": user_persona.get("inferred_trip_purpose", "unknown"),
                    "budget": user_persona.get("budget_sensitivity", "medium"),
                    "travel_style": user_persona.get("preferred_travel_style", [])
                }
            }

            user_prompt = f"""
            Analyze this query and decide the optimal processing mode.

            Data:
            {json.dumps(content, indent=2)}

            Consider:
            - Query intent (search, question, preference statement, planning)
            - Complexity level
            - Whether multiple hotels need evaluation
            - If user is expressing preferences vs seeking recommendations
            """

            raw_response = llm_json_response(
                META_ORCHESTRATOR_SYSTEM_PROMPT,
                user_prompt,
                model="gpt-4o-mini",
                temperature=0.3
            )

            routing = json.loads(raw_response)

            # Store routing decision
            self.routing_history.append({
                "query": user_query,
                "routing": routing
            })

            return routing

        except Exception as e:
            print(f"Error in meta-orchestrator: {e}")
            # Default fallback routing
            return {
                "primary_mode": "debate_mode",
                "confidence": 0.5,
                "reasoning": "Fallback to debate mode due to routing error",
                "enable_debate": True,
                "enable_persona_evolution": True,
                "enable_trip_composer": False,
                "suggested_temperature": 0.7,
                "query_complexity": "moderate"
            }

    def get_routing_summary(self, routing: Dict) -> str:
        """
        Get human-readable routing summary

        Args:
            routing: Routing decision dictionary

        Returns:
            Formatted summary string
        """
        mode_icons = {
            "debate_mode": "🎭",
            "quick_answer": "⚡",
            "persona_update": "👤",
            "itinerary_generation": "🗓️",
            "comparison_mode": "⚖️"
        }

        icon = mode_icons.get(routing.get("primary_mode", ""), "🤖")
        mode = routing.get("primary_mode", "unknown").replace("_", " ").title()
        confidence = routing.get("confidence", 0.0) * 100
        complexity = routing.get("query_complexity", "moderate").title()

        summary = f"""
{icon} Processing Mode: {mode}
📊 Confidence: {confidence:.0f}%
🎯 Complexity: {complexity}
💭 Reasoning: {routing.get('reasoning', 'N/A')}

Active Subsystems:
  • Multi-Agent Debate: {'✅' if routing.get('enable_debate') else '❌'}
  • Persona Evolution: {'✅' if routing.get('enable_persona_evolution') else '❌'}
  • Trip Composer: {'✅' if routing.get('enable_trip_composer') else '❌'}
        """.strip()

        return summary

    def get_history_summary(self) -> str:
        """Get summary of routing decisions made in session"""
        if not self.routing_history:
            return "No routing decisions made yet."

        summary = f"📊 Routing History ({len(self.routing_history)} decisions):\n\n"

        for i, entry in enumerate(self.routing_history[-5:], 1):  # Last 5 decisions
            query = entry['query'][:50] + "..." if len(entry['query']) > 50 else entry['query']
            mode = entry['routing'].get('primary_mode', 'unknown')
            summary += f"  {i}. '{query}' → {mode}\n"

        return summary


if __name__ == "__main__":
    # Test meta-orchestrator
    print("🧠 Testing Meta-Orchestrator...")
    print("=" * 60)

    orchestrator = MetaOrchestrator()

    test_queries = [
        "Find me a quiet hotel for remote work in Miami",
        "What's the pool like at The Chromatic Loft?",
        "I really prefer hotels with good breakfast",
        "Plan my 3-day trip to Orlando",
        "Compare Hotel Sunshine vs Moonlight Inn"
    ]

    sample_persona = {
        "inferred_trip_purpose": "leisure",
        "budget_sensitivity": "medium",
        "preferred_travel_style": ["slow travel"]
    }

    for query in test_queries:
        print(f"\n🔍 Query: '{query}'")
        routing = orchestrator.decide_routing(query, sample_persona)
        print(orchestrator.get_routing_summary(routing))
        print("-" * 60)

    print("\n" + orchestrator.get_history_summary())
