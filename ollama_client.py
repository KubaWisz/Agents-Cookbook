import json
import urllib.request
from functions import parse_json_response

#defining local OLLAMA models, but you set this up for Anthropic or OpenAI
OLLAMA_URL="http://localhost:11434/api/chat"
MODEL = "ministral-3:3b"

def ask_ollama(system_prompt, user_prompt):
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["message"]["content"]

# model request that returns JSON response
def ask_ollama_json(system_prompt, user_message):
    data = ask_ollama(system_prompt, user_message)
    print("RAW JSON RESPONSE:\n" + data)
    return parse_json_response(data)

