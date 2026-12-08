from agents import manager_agent


def main():
    task = input("Enter a task for the Manager: ")

    result = manager_agent(task)

    print("\n" + "=" * 60)
    print("SPECIALIST RESULTS")
    print("=" * 60)


    print(result)


if __name__ == "__main__":
    main()