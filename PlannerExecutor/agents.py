import sys
import json
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from ollama_client import ask_ollama, ask_ollama_json

def create_plan(objective):

    system_prompt = """
        You are a planning agent.
        Break the user's objective into a small number of concrete, ordered tasks that another agent can execute.

        User objective {objective}

        Return ONLY valid JSON in this format:
        {
            "objective": "...",
            "tasks": [
                {
                    "id": 1,
                    "description": "..."
                },
                {
                    "id": 2,
                    "description": "..."
                }
            ]
        },

        Rules:
        - Create 3-6 tasks
        - Tasks should be concrete and actionable
        - Tasks should be ordered logically
        - Do not perform tasks yourself
        - Do not include markdown
        - "description" should contain no line breaks

    """
    return ask_ollama_json(system_prompt,objective)


def execute_task(task, previous_results):

    context = json.dumps(previous_results, indent=4)

    prompt = """
    You are an exection agent.

    Complete the following task:

    {task[description]}

    Previous task results:

    {context}

    Use previous results when they are relevant

    Provide a concise result that can be passed to another component of the system.

    Do not discuss the planning process
    """

    return ask_ollama(prompt, task["description"])

def run_workflow(objective):
    print("\n=== PLANNING ===")

    plan = create_plan(objective)

    results = []

    print("\n=== EXECUTION ===")



    for task in plan["tasks"]:
        print(f"\nExecuting task {task['id']}:")

        result= execute_task(task, results)

        results.append({
            "task": task,
            "result": result
        })

        return result


def synthesize_results(objective, results):
    formatted_results = json.dumps(results, indent=4)

    prompt = """
    You are the final synthesis agent.

    Original abjective: {objective}

    The execution agents produced the following results:

    {formatted_results}

    Create a concuse final answer addressing the original objective.

    Clearly distinguish:
    -findings
    -reasoning
    -recommendation

    Do not mention the internal agents or workflow.
    """

    return ask_ollama(prompt,formatted_results)