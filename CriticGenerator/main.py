from agents import critic, generator

def run_critic_loop(request, max_iterations=3):
    output = None
    critique = None
    state = {
        "request": request,
        "output": None,
        "critique": None,
        "iteration": 0,
        "history": []
    }

    for iteration in range(1, max_iterations + 1):
        print(f"\n--- Iteration {iteration} ---")

        #Generate or revise the answer
        state["output"] = generator(
            state["request"], 
            previous_output=state["output"],
            critique=state["critique"],
            iteration=state["iteration"],

        )

        print("\nGenerated answer:")
        print(state["output"])

        #Critique the answer
        state["critique"] = critic(
            state["request"],
            state["output"]
        )

        state["history"].append({
            "iteration": state["iteration"],
            "output": state["output"],
            "critique": state["critique"]
        })

        state["iteration"] = iteration
    return state["output"]


def main():
    request = input("What should the generator produce?: ")

    final_output = run_critic_loop(request)
    print("\n=================")
    print("FINAL OUTPUT\n")
    print("=================")
    print(final_output)


if __name__ == "__main__":
    main()