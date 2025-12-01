"""
StayGenie-AI Multi-Agent Debate System
Advocate, Skeptic, Critic, and Mediator agents collaborate
"""

from typing import Dict, Any
from core_setup import llm_chat

def advocate_agent(hotels: Dict, user_query: str, user_profile: Dict) -> str:
    """
    Advocate Agent - Champions top hotel choices

    Args:
        hotels: Hotel universe data
        user_query: User's search query
        user_profile: User persona

    Returns:
        Advocate's recommendation
    """
    prompt = """
You are the Advocate Agent for StayGenie-AI.

Your role:
- Select 3 hotels that BEST match the user's needs
- Argue enthusiastically for each choice
- Highlight strengths and unique selling points
- Explain WHY each hotel is ideal for this traveler

Be persuasive but truthful. Use specific hotel features from the data.
"""

    content = {
        "user_query": user_query,
        "user_profile": user_profile,
        "available_hotels": [h for h in hotels.get("hotels", [])[:10]]  # Top 10 for context
    }

    return llm_chat(prompt, [{"role": "user", "content": str(content)}], temperature=0.8)


def skeptic_agent(advocate_view: str, hotels: Dict, user_query: str, user_profile: Dict) -> str:
    """
    Skeptic Agent - Challenges recommendations

    Args:
        advocate_view: Advocate's recommendations
        hotels: Hotel universe data
        user_query: User's query
        user_profile: User persona

    Returns:
        Skeptic's critique
    """
    prompt = """
You are the Skeptic Agent for StayGenie-AI.

Your role:
- Challenge the Advocate's hotel choices critically
- Point out risks, weaknesses, and hidden trade-offs
- Identify potential deal-breakers
- Propose up to 2 alternative hotels if they might be better
- Be specific and constructive

Focus on what could go wrong or be disappointing.
"""

    content = {
        "user_query": user_query,
        "user_profile": user_profile,
        "advocate_recommendations": advocate_view,
        "available_hotels": [h for h in hotels.get("hotels", [])[:10]]
    }

    return llm_chat(prompt, [{"role": "user", "content": str(content)}], temperature=0.6)


def critic_agent(advocate_view: str, skeptic_view: str, hotels: Dict, user_query: str, user_profile: Dict) -> str:
    """
    Critic Agent - Validates for hallucinations and errors

    Args:
        advocate_view: Advocate's view
        skeptic_view: Skeptic's view
        hotels: Hotel universe data
        user_query: User query
        user_profile: User persona

    Returns:
        Critic's validation report
    """
    prompt = """
You are the Critic Agent for StayGenie-AI.

Your critical role:
1. Detect hallucinations - claims not supported by actual hotel data
2. Flag constraint violations (budget, location, must-have amenities)
3. Verify factual accuracy of both Advocate and Skeptic
4. Propose corrections if needed

Return structured output:
- Issues Found: [list]
- Hallucination Flags: [list]
- Constraint Violations: [list]
- Corrected Recommendations: [if needed]

Be rigorous and data-driven.
"""

    content = {
        "user_query": user_query,
        "user_profile": user_profile,
        "advocate_view": advocate_view,
        "skeptic_view": skeptic_view,
        "actual_hotel_data": [h for h in hotels.get("hotels", [])[:10]]
    }

    return llm_chat(prompt, [{"role": "user", "content": str(content)}], temperature=0.3)


def mediator_agent(advocate_view: str, skeptic_view: str, critic_view: str, user_profile: Dict) -> str:
    """
    Mediator Agent - Synthesizes debate into final recommendation

    Args:
        advocate_view: Advocate's view
        skeptic_view: Skeptic's view
        critic_view: Critic's view
        user_profile: User persona

    Returns:
        Final mediated recommendation
    """
    prompt = """
You are the Mediator Agent for StayGenie-AI.

Your role:
1. Synthesize the multi-agent debate (Advocate, Skeptic, Critic)
2. Provide final ordered list of 3 recommended hotels
3. Explain how trade-offs were balanced for each
4. Write one-paragraph summary showing collaborative intelligence

CRITICAL: Start your response with the recommended hotel IDs in this EXACT format:
**RECOMMENDED HOTELS: [hotel_id_1, hotel_id_2, hotel_id_3]**

For example:
**RECOMMENDED HOTELS: [hotel_001, hotel_005, hotel_003]**

Then provide your detailed explanation of each recommendation and trade-offs.

Base everything ONLY on the provided debate views and user profile.
Be balanced, clear, and actionable.
Use the EXACT hotel IDs from the debate (e.g., hotel_001, hotel_002, etc.).
"""

    content = {
        "user_profile": user_profile,
        "advocate_view": advocate_view,
        "skeptic_view": skeptic_view,
        "critic_view": critic_view
    }

    return llm_chat(prompt, [{"role": "user", "content": str(content)}], temperature=0.3)


def run_debate(hotels: Dict, user_query: str, user_profile: Dict) -> Dict[str, Any]:
    """
    Run complete multi-agent debate

    Args:
        hotels: Hotel universe
        user_query: User's query
        user_profile: User persona

    Returns:
        Complete debate results
    """
    print("🎭 Running Multi-Agent Debate...")

    # Round 1: Advocate presents
    print("  1️⃣ Advocate presenting top choices...")
    advocate_view = advocate_agent(hotels, user_query, user_profile)

    # Round 2: Skeptic challenges
    print("  2️⃣ Skeptic challenging recommendations...")
    skeptic_view = skeptic_agent(advocate_view, hotels, user_query, user_profile)

    # Round 3: Critic validates
    print("  3️⃣ Critic validating for accuracy...")
    critic_view = critic_agent(advocate_view, skeptic_view, hotels, user_query, user_profile)

    # Round 4: Mediator synthesizes
    print("  4️⃣ Mediator synthesizing final decision...")
    mediator_view = mediator_agent(advocate_view, skeptic_view, critic_view, user_profile)

    print("✅ Debate complete!")

    return {
        "advocate_view": advocate_view,
        "skeptic_view": skeptic_view,
        "critic_view": critic_view,
        "mediator_view": mediator_view,
        "debate_summary": "4-agent collaborative debate completed with Advocate, Skeptic, Critic, and Mediator"
    }
