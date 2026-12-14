import sys
import api_agent
import sdk_agent


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode not in ("api", "sdk", "both"):
        print("Usage: python main.py [api|sdk|both]")
        return

    while True:
        question = input("\nQuestion (or 'exit'): ")
        if question.strip().lower() == "exit":
            break

        if mode in ("api", "both"):
            print("\n--- API ---")
            print(api_agent.run_agent(question))

        if mode in ("sdk", "both"):
            print("\n--- SDK ---")
            print(sdk_agent.run_agent(question))


if __name__ == "__main__":
    main()