from agents.github_agent import run_agent

def main():
    prompt = input("Enter your prompt: ")
    result = run_agent(prompt)

    print("\n✅ Done:")
    print(result)


if __name__ == "__main__":
    main()