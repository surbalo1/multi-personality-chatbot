# utils.py
# This file handles the LLM connection and related helper functions.

from openai import OpenAI
import os

# ---------------------------------------------------------------
# API CONFIGURATION
# ---------------------------------------------------------------
# Set up the client to connect to Groq’s OpenAI-compatible endpoint.
# The key is read from the GROQ_API_KEY environment variable. Never write it here.

BASE_URL = "https://api.groq.com/openai/v1"


def get_client() -> OpenAI:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Set the GROQ_API_KEY environment variable first.")
    return OpenAI(api_key=api_key, base_url=BASE_URL)


# ---------------------------------------------------------------
# QUERY FUNCTION
# ---------------------------------------------------------------
def query_llm(message: str) -> str:
    """
    Sends a message to the LLM and returns its response.

    Args:
        message (str): The input prompt to send.
    Returns:
        str: The models text response.
    """
    response = get_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content