from ev.llm.ollama_client import OllamaClient


def main():
    client = OllamaClient()

    response = client.generate_response(
        "In one sentence, explain what a microservice is."
    )

    print(f"E.V.: {response}")


if __name__ == "__main__":
    main()