# main.py
from agent.agent_core import run_agent
from agent.verifier import verify

def main():
    print("=== Interactive Agentic QA ===")
    print("Type 'exit' to quit\n")

    while True:
        query = input("Question: ").strip()
        if query.lower() in {"exit", "quit"}:
            break

        answer = run_agent(query)
        verification = verify(answer)

        print("\nAnswer:")
        print(answer)
        print("\nVerification:")
        print(verification)
        print("-" * 50)

if __name__ == "__main__":
    main()
