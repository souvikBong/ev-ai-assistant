from ev.core.assistant import Assistant
from ev.llm.ollama_client import OllamaClient


def main():
    llm_client = OllamaClient()
    assistant = Assistant(llm_client)

    print("E.V. systems online.")
    print("Type 'exit' to shut down.")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("E.V.: Systems shutting down.")
            break

        response = assistant.ask(user_input)
        print(f"E.V.: {response}")


if __name__ == "__main__":
    main()