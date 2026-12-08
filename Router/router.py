import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama_json

#Basic prompt parameters for routing agent
def route_request(request):
    system_prompt = """
    You are a routing agent.
    
    Your job is to determine which specialist should handle the user's request.
    
    Available specialists:
    
    finance:
    Questions involving investing, stocks, ETFs,
    bonds, retirement, or personal finance.

    tech:
    Questions involving programming, software,
    cloud, infrastructure, APIs, databases,
    DevOps, or cybersecurity.

    general:
    Questions that don't clearly belong to
    finance or technology.Return 

    If confidence is below 0.60,
    select "uncertain".
    
    ONLY valid JSON in this format:

    {
        "agent": "finance",
        "reason": "short explanation"
        "confidence": "scale 0.0-1.0 that reflects how confident you are in your choice"
    }

    The agent must be exactly one of:

    finance
    tech
    general
    uncertain
    """

    result = ask_ollama_json(
        system_prompt,
        request,
    )

    return result