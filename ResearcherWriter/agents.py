import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama, ask_ollama_json


def researcher_agent(question):
    system_prompt = """
    You are a researcher agent. 
    
    Your job is to analyze the user's question and produce structured research notes for another agent.
    
    Return ONLY valid JSON, checking for proper closing bracket structure.

    The JSON must contain these fields:

    {
        "claims": [],
        "pros": [],
        "cons": [],
        "considerations": []
    }

    Do not write the final answer.
    
    """
    
    user_prompt = f"""Research this question: {question}
    """

    response = ask_ollama_json(system_prompt, user_prompt)

    print("Researcher agent response:\n", response, "\n")

    #json specific formating, might be model specific, but this is to ensure that the response is valid json
    # if response.startswith("```json"):
    #     response = response[7:]

    # if response.endswith("```"):
    #     response = response[:-3]

    # response = response.strip()


    #returns a python dictionary with research notes
    return response

#intakes question and research output and passes to model for reasoning
def writer_agent(question, research):
    system_prompt = """
    You are a writing agent.

    Use the supplied research as your primary source. 
    Do not perform a new research process.

    Write for an intelligent general audience.
    Explain the subject clearly and organize the answer logically.
    """
    user_prompt = f"""
    Original question:: 
    {question}

    Research notes:

    {json.dumps(research, indent=2)}
    

    Using these research notes, write the final answer.
    """

    return ask_ollama(system_prompt, user_prompt)