import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama, ask_ollama_json
from concurrent.futures import ThreadPoolExecutor


def architecture_researcher(request):
    prompt = """
    You are a software architecture researcher. 
    Analyze the following request specifically from an application architecture perspective.
    What architectural characteristics create scalability
    or maintainability risks?
    Focus on:
    -Architecture
    -Scalability
    -Dependencies
    -Techincal debt
    -Major marchitectural risks

    Return JSON with exactly this structure:

    {{
        "findings": [],
        "risks": [],
        "questions": [],
    }}

    Do not put any line breaks into any fields inside the JSON object.
    """
    return ask_ollama_json(prompt, request)

def security_researcher(request):
    prompt = """
    You are a cybersecurity researcher.
    Analyze the following request specifically from a software security perspective.
    What characteristics create security or compliance risks?
    Focus on:
    -Application security
    -Identity and access management
    -Vulnerability management
    -Security controls
    -Major security risks

    Return JSON with exactly this structure:

    {{
        "findings": [],
        "risks": [],
        "questions": [],
    }}

    Do not put any line breaks into any fields inside the JSON object.
    """

    return ask_ollama_json(prompt, request)

def sdlc_researcher(request):
    prompt = """
    You are a software development lifecycle researcher.
    Analyze the following request specifically from an SDLC and engineering-process perspective.
    What engineering-process characteristics create release,
    quality, or operational risks?
    Focus on:
    - Development processes
    - Testing
    - CI/CD
    - Deployment
    - Release management
    - Operational maturity

    Return JSON with exactly this structure:

    {{
        "findings": [],
        "risks": [],
        "questions": [],
    }}

    Do not put any line breaks into any fields inside the JSON object.
    """

    return ask_ollama_json(prompt, request)

def run_sequential(request):
    architecture = architecture_researcher(request)
    security = security_researcher(request)
    sdlc = sdlc_researcher(request)

    return {
        "architecture": architecture,
        "security": security,
        "sdlc": sdlc
    }

def run_parallel(request):

    with ThreadPoolExecutor(max_workers=3) as executor:
        architecture_future = executor.submit(
            architecture_researcher,
            request
        )

        security_future = executor.submit(
            security_researcher,
            request
        )

        sdlc_future = executor.submit(
            sdlc_researcher,
            request
        )

        architecture = architecture_future.result()
        security = security_future.result()
        sdlc = sdlc_future.result()

        return {
            "architecture": architecture,
            "security": security,
            "sdlc": sdlc
        }

def synthesize_results(request, results):
    prompt = f"""
    You are the lead tech analyst.
    You have received three independent research reports about the same company.
    
    Architecture Research:
    {results["architecture"]}
    Security Research:
    {results["security"]}
    SDLC Research:
    {results["sdlc"]}
    Synthesize the research into one concise statement.

    Identify:
    1. Most important findings
    2. Major risks
    3. Areas where multiple researchers identified related issues
    4. Important differences between the researchers
    5. Recommended follow-up questions

    Do not invent facts that are not supported by the research.
    """

    return ask_ollama(prompt, request)

def main():
    request = """
    Analyze a fictional SaaS company that operates a
    multi-tenant web application hosted in AWS.
    The application has grown rapidly and the engineering
    team is concerned about technical debt, security,
    deployment reliability, and scalability.
    """

    #results = run_sequential(request)
    results = run_parallel(request)

    final_answer = synthesize_results(
        request,
        results
    )

    print("===FINAL ASSESSMENT===")
    print(final_answer)

if __name__ == "__main__":
    main()

