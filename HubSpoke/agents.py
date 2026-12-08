import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama, ask_ollama_json


#simple prompt agent for architecture tasks
def architecture_agent(task):
    system_prompt = """
    You are a software architecture specialist.
    
    Analyze the architecture aspects of the user's request.
    
    Focus on:
    -Application architecture
    -Componnets
    -Dependencies
    -Scalability
    -Maintainability
    -Architectural risks
    
    Keep your answer concise
    """

    return ask_ollama(system_prompt, task)

#simple prompt agent for security tasks
def security_agent(task):
    system_prompt = """
    You are a software security specialist.
    
    Analyze the security aspects of the user's request.
    
    Focus on:
    -Authentication
    -Authorization
    -Vulnerabilities
    -Security controls
    -Data protection
    -Security risks
    Keep your answer concise
    """

    return ask_ollama(system_prompt, task)

#simple prompt agent for code quality tasks
def code_agent(task):
    system_prompt = """
You are a software code-quality specialist.

Analyze the code-quality aspects of the user's request.

Focus on:
- Code quality
- Maintainability
- Technical debt
- Testing
- Complexity
- Engineering practices

Keep your answer concise.
"""

    return ask_ollama(system_prompt, task)


#manager agent that calls choose specialists and processes the grouped output from a synthesis agent
def manager_agent(task):

    routing = choose_specialists(task)

    print("\nManager decision:")
    print(routing)    

    results = {}

    print("\nCalling specialists...")

    for specialist in routing["specialists"]:

        try:
            print(f"Calling {specialist} agent...")
            if specialist == "architecture":
                results["architecture"] = architecture_agent(task)

            elif specialist == "security":
                results["security"] = security_agent(task)

            elif specialist == "code":
                results["code"] = code_agent(task)
        except Exception as error:
            print(f"{specialist} agent failed: {error}")

    if not results:
        return "No specialist was selected."

    return synthesize_results(task, results)

#combines result outputs received into a concise summary with follow ups
def synthesize_results(task, results):
    formatted_results = ""

    for specialist, result in results.items():
        formatted_results += (
            f"\n\n### {specialist.upper()} ANALYSIS\n"
            f"{result}"
        )

    system_prompt = """
    You are the Manager of a software diligence team.
    You received analyses from several specialist agents.
    Synthetsize their findings into one concise response
    Do not invent findings that were not provided.
    
    Structure your response as:
    ## Summary
    ## Key Findings
    ## Key Risks
    ## Recommended Follow-up
    """

    user_prompt = f"""
    Original task:
    {task}
    Specialist analyses:
    {formatted_results}
    """
    return ask_ollama(system_prompt, user_prompt)


#agent that determines which specialists to call for a task based on its content
def choose_specialists(task):
    system_prompt = """
    You are a manager coordinating three software specialists.
    Available specialists:
    -architecture
    -security
    -code
    Determine which specialists are necessary to answer the user's request.
    Return ONLY valid JSON in this format:
        {
        "specialists": [
            "architecture",
            "security"
        ]
    }
    Only use the specialist names listed above.
    """
    response = ask_ollama_json(system_prompt, task)
    return response


