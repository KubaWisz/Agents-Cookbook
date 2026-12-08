from agents import researcher_agent, writer_agent

def main():
    question = input("What would you like me to research?")

    print("\n=== RESEARCHER ===\n")

    research = researcher_agent(question)

    print("\n=== WRITER ===\n")

    answer = writer_agent(question, research)

    print(answer)


if __name__ == "__main__":
    main()