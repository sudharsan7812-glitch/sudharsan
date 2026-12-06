"""Show system prompts and independent requests using the llm library."""

import sys

import llm

MODEL = "groq/openai/gpt-oss-120b"  # Preserved from the reference example.
TUTOR_RULE = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)


def main():
    try:
        model = llm.get_model(MODEL)
        # These are independent calls, so each needs the system instruction.
        response_1 = model.prompt("What is a Python list?", system=TUTOR_RULE)
        print("Call 1 (list):")
        print(response_1.text())
        print("-" * 40)

        response_2 = model.prompt("What is a Python dictionary?", system=TUTOR_RULE)
        print("Call 2 (dictionary - independent):")
        print(response_2.text())
        print("-" * 40)
    except Exception as error:
        sys.exit(f"Could not complete the Groq prompts: {error}")


if __name__ == "__main__":
    main()
