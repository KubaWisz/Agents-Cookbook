import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama

#Agents here are what is available for use in this project. Agents added here can only be used by 
#the rest of the project once they are also added to prompt in route_request in router.py


def finance_agent(request):
    system_prompt =  """
    You are a finance specialist. 

    Answer questions about:
    -invensting
    -stocks
    -ETFs
    -bonds
    -retirement
    -personal finance

    Be concise and explain concepts clearly.
    """

    return ask_ollama(system_prompt, request)

def tech_agent(request):
    system_prompt =  """
    You are a software technology specialist.

    Answer questions about:
    - programming
    - software architecture
    - cloud
    - infrastructure
    - APIs
    - databases
    - DevOps
    - cybersecurity

    Be technically accurate and explain concepts clearly.
    """
    return ask_ollama(system_prompt, request)

def general_agent(request):
    system_prompt =  """
    You are a general-purpose assistant.

    Answer questions that don't clearly belong
    to finance or technology.

    Be concise and helpful.
    """
    return ask_ollama(system_prompt, request)