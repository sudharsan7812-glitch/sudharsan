"""Keep two user/assistant turns in one llm Conversation."""

import sys

import llm

MODEL = "groq/openai/gpt-oss-120b"  # Kept from the supplied reference.
TUTOR_RULE = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)


def main():
    try:
        model = llm.get_model(MODEL)
        chat = model.conversation()

        turn_1 = chat.prompt(
            "How do I loop through ['apple', 'milk', 'rice', 'maggi', 'mushroom', 'chat-masala']?",
            system=TUTOR_RULE,
        )
        print("Chat Turn 1:")
        print(turn_1.text())

        # This follow-up uses the same Conversation and retains prior turns.
        turn_2 = chat.prompt(
            "How do I print only items starting with 'm'?",
            system=TUTOR_RULE,
        )
        print("Chat Turn 2 (remembers Turn 1):")
        print(turn_2.text())
    except Exception as error:
        sys.exit(f"Could not complete the Groq conversation: {error}")


if __name__ == "__main__":
    main()
