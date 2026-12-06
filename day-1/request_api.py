import os
import sys
import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "qwen/qwen3.8-27b"  # Preserved from the reference example.


def main():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        sys.exit("GROQ_API_KEY is not set. Copy .env.example to .env and set your key.")

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are an AI tutor."},
            {"role": "user", "content": "Explain transformers in simple terms."},
        ],
    }
    try:
        response = requests.post(
            API_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
    except requests.Timeout:
        sys.exit("The Groq request timed out. Please try again.")
    except requests.HTTPError as error:
        detail = error.response.text[:1000] if error.response is not None else str(error)
        sys.exit(f"Groq API returned an HTTP error: {detail}")
    except requests.RequestException as error:
        sys.exit(f"Could not reach the Groq API: {error}")

    try:
        result = response.json()
        print(result["choices"][0]["message"]["content"])
    except (ValueError, KeyError, IndexError, TypeError) as error:
        sys.exit(f"Groq returned an unexpected response: {error}")


if __name__ == "__main__":
    main()
