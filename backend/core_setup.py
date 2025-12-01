"""
StayGenie-AI Core Setup
OpenAI client configuration and helper functions
"""

import os
from typing import List, Dict, Any
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))

def llm_chat(
    system_prompt: str,
    messages: List[Dict[str, str]],
    model: str = "gpt-4o-mini",
    temperature: float = 0.7
) -> str:
    """
    Helper function for simple chat completion

    Args:
        system_prompt: System instruction for the model
        messages: List of conversation messages
        model: OpenAI model to use
        temperature: Creativity level (0-1)

    Returns:
        Model's response as string
    """
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": system_prompt}] + messages,
            temperature=temperature,
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"


def llm_json_response(
    system_prompt: str,
    user_prompt: str,
    model: str = "gpt-4o-mini",
    temperature: float = 0.7
) -> str:
    """
    Helper for getting JSON responses from LLM

    Args:
        system_prompt: System instruction
        user_prompt: User query
        model: OpenAI model
        temperature: Creativity level

    Returns:
        JSON string response
    """
    messages = [{"role": "user", "content": user_prompt}]
    return llm_chat(system_prompt, messages, model, temperature)
