import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama, ask_ollama_json

def generator(request, previous_output=None, critique=None, iteration=1):
    system_prompt = """
    You are a Generator Agent.

    Your job is to product the best possible answer to the user's request.

    If a previous answer and critique are provided, revise the previous answer using the critique.

    Do not discuss the revision process.
    Return only the final answer.
    """

    if previous_output is None:
        user_prompt = """
            User request:
            {request}

            Produce the best possible answer.
            """
    else:
        user_prompt = """
        User request:
        {request}
        This is revision iteraation {iteration}.
        Previous answer:
        {previous_output}
        Critique of the previous answer:
        {critique}
        Revise the previous answer to address the critique.
        Return the improved answer only.
        """
    return ask_ollama(system_prompt, user_prompt)


    

def critic(request, output):
    system_prompt = """
    You are a Critic Agent.
    Your job is to evaluate the generated answer against the user's request.

    Evaluate:

    1.Accuracy
    2.Completeness
    3.Relevance
    4.Clarity
    5.Whether the answer actually satisfies the request

    Return JSON in exactly this structure:
    {
        "pass": true,
        "score": 8,
        "issues": [],
        "feedback": "The answer satisfies the request."
    }

    Do not put any line breaks into any fields inside the JSON object.

    The score should be from 1 to 10.

    Set "pass" to true only if the answer is good enogh to be considered complete and satisfactory.

    If the answer needs improvement, set "pass" to false and provide specific issues and actionable feedback.
    """

    user_prompt = """
    User Request:
    {request}
    GENERATED ANSWER:
    {output}
    Evaluate the generated answer:
    """

    return ask_ollama_json(system_prompt, user_prompt)