"""Make one basic prompt using the llm library and Groq provider."""

import sys

import llm

MODEL = "groq/openai/gpt-oss-120b"  # Preserved from the reference example.


def main():
    try:
        model = llm.get_model(MODEL)
        response = model.prompt("Explain artificial intelligence in simple words.")
        print(response.text())
    except Exception as error:
        sys.exit(f"Could not complete the Groq prompt: {error}")


if __name__ == "__main__":
    main()
