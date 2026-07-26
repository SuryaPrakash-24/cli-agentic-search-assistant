from agent import ClaudeAgent


def main():
    agent = ClaudeAgent()

    print("CLI Agentic Search Assistant")
    print("Type 'exit' or 'quit' to stop.\\n")

    while True:
        user_input = input("Ask something: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Exiting program. Goodbye!")
            break

        try:
            answer = agent.run(user_input)
            print(f"\n{answer}\n")
        except Exception as e:
            print(f"Unexpected error: {e}\\n")


if __name__ == "__main__":
    main()
