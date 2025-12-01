"""
StayGenie-AI User Persona Modeler
Generates and evolves user travel profiles
"""

import json
from typing import Dict, List, Optional
from core_setup import llm_json_response

PERSONA_SYSTEM_PROMPT = """
You are a User Persona Modeling Agent for StayGenie-AI travel assistant.

Given:
- previous_persona (may be None or partial)
- conversation_history (list of user/assistant messages)

Produce an UPDATED persona object that captures:
{
  "risk_tolerance": "low|medium|high",
  "budget_sensitivity": "low|medium|high",
  "accessibility_needs": ["list of specific needs"],
  "preferred_travel_style": ["slow travel", "nightlife", "remote-work", "family-friendly", "adventure", etc.],
  "hotel_preferences": {
    "noise_tolerance": "low|medium|high",
    "distance_tolerance": "walkable|moderate|far_ok",
    "room_size_importance": "low|medium|high",
    "amenity_priorities": ["wifi", "pool", "gym", "breakfast", etc.]
  },
  "inferred_trip_purpose": "business|leisure|family|romantic|other",
  "evolution_explanation": "short natural language summary of what changed from previous persona"
}

Return ONLY valid JSON.
"""

class PersonaModeler:
    """Generates and tracks evolving user personas"""

    def __init__(self):
        self.current_persona = None

    def update_persona(self, previous_persona: Optional[Dict], conversation_history: List[Dict[str, str]]) -> Dict:
        """
        Update user persona based on conversation

        Args:
            previous_persona: Existing persona or None
            conversation_history: List of conversation messages

        Returns:
            Updated persona dictionary
        """
        if not conversation_history:
            return previous_persona or self._get_default_persona()

        try:
            content = {
                "previous_persona": previous_persona,
                "conversation_history": conversation_history[-10:]  # Last 10 messages for context
            }

            user_prompt = f"""
Analyze the conversation and generate/update the user persona.

Data:
{json.dumps(content, indent=2)}

Extract travel preferences, constraints, and personality from the conversation.
If this is the first interaction, create a new persona.
If updating, explain what evolved from the previous persona.
"""

            raw_response = llm_json_response(
                PERSONA_SYSTEM_PROMPT,
                user_prompt,
                model="gpt-4o-mini",
                temperature=0.5
            )

            persona = json.loads(raw_response)
            self.current_persona = persona
            return persona

        except Exception as e:
            print(f"Error updating persona: {e}")
            return previous_persona or self._get_default_persona()

    def _get_default_persona(self) -> Dict:
        """Get default persona for new users"""
        return {
            "risk_tolerance": "medium",
            "budget_sensitivity": "medium",
            "accessibility_needs": [],
            "preferred_travel_style": [],
            "hotel_preferences": {
                "noise_tolerance": "medium",
                "distance_tolerance": "moderate",
                "room_size_importance": "medium",
                "amenity_priorities": []
            },
            "inferred_trip_purpose": "leisure",
            "evolution_explanation": "Initial default persona - no conversation history yet"
        }

    def get_persona_summary(self, persona: Optional[Dict] = None) -> str:
        """
        Get human-readable persona summary

        Args:
            persona: Persona dict or use current

        Returns:
            Formatted summary string
        """
        p = persona or self.current_persona or self._get_default_persona()

        return f"""
📊 User Persona Profile:
   • Trip Purpose: {p.get('inferred_trip_purpose', 'unknown')}
   • Budget Sensitivity: {p.get('budget_sensitivity', 'medium')}
   • Travel Style: {', '.join(p.get('preferred_travel_style', [])) or 'Not specified'}
   • Noise Tolerance: {p.get('hotel_preferences', {}).get('noise_tolerance', 'medium')}
   • Top Amenity Priorities: {', '.join(p.get('hotel_preferences', {}).get('amenity_priorities', [])[:3]) or 'None yet'}
   • Accessibility Needs: {', '.join(p.get('accessibility_needs', [])) or 'None'}
   • Evolution: {p.get('evolution_explanation', 'No changes yet')}
        """.strip()
