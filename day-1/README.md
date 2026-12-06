# 🐍 Day 01 | Your First Groq-Powered Python Scripts

**A small, hands-on launchpad for connecting Python to a language model.**

This lesson moves from a single prompt to a conversation with memory. Along the way, you’ll see what a system instruction does and what happens when Python calls the Groq HTTP endpoint directly.

---

## The route through Day 01

```text
One prompt  →  Guided prompts  →  Direct HTTP  →  Conversation memory
```

| Stop | Script | Try this idea |
| --- | --- | --- |
| 01 | `1_groq_demo.py` | Ask once, read one response |
| 02 | `2_groq_message_response.py` | Give the model a tutor role; compare two separate requests |
| 03 | `request_api.py` | Build a JSON request and send it with `requests` |
| 04 | `3_groq_chat.py` | Ask a follow-up in the same `Conversation` |

## Folder map

```text
day-1/
├── 1_groq_demo.py              # first prompt
├── 2_groq_message_response.py  # system prompt + independent calls
├── request_api.py              # direct REST request
├── 3_groq_chat.py              # multi-turn conversation
├── requirements.txt            # Python packages
├── .env.example                # safe configuration template
├── .gitignore                  # keeps local secrets out of Git
└── README.md
```

## Get ready

From this folder, activate the repository’s existing environment and install the packages:

```powershell
..\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create your local key file from the template, then edit it to add your own Groq key:

```powershell
Copy-Item .env.example .env
```

The scripts read `GROQ_API_KEY` from the process environment. They do **not** load `.env` automatically. In PowerShell, load the value for the current window without putting the key into the script:

```powershell
$env:GROQ_API_KEY = (Get-Content .env | Where-Object { $_ -match '^GROQ_API_KEY=' }) -replace '^GROQ_API_KEY=', ''
```

Keep `.env` private. The folder’s `.gitignore` excludes it. Never paste a real key into a README, source file, screenshot, or chat.

## Run one lesson at a time

```powershell
python .\1_groq_demo.py
python .\2_groq_message_response.py
python .\request_api.py
python .\3_groq_chat.py
```

These are live API examples. Each run uses quota; scripts 02 and 04 make two requests apiece. Start with script 01 and run the others only when you want to explore their specific concepts.

## What’s happening in the examples?

### 01 · A prompt and a response

`1_groq_demo.py` sends a short question through the `llm` Python package. It’s the smallest end-to-end example: choose a model, send text, display the response.

### 02 · Same tutor, separate requests

`2_groq_message_response.py` adds a system instruction that asks for beginner-friendly explanations. The list question and dictionary question are independent calls, so the instruction is supplied to each one.

### 03 · Python speaks HTTP

`request_api.py` sends a `POST` request to Groq’s Chat Completions endpoint. The code sets an authorization header, sends a JSON body, waits up to 30 seconds, checks for HTTP errors, and extracts the reply.

### 04 · A conversation remembers

`3_groq_chat.py` creates one `llm` Conversation and sends a follow-up through that same object. This demonstrates how conversation history can provide context across turns.

## Packages and model names

`requirements.txt` includes `llm`, its Groq provider plugin `llm-groq`, and `requests` for the direct HTTP example. The `llm` examples use `groq/openai/gpt-oss-120b`. The direct request keeps `qwen/qwen3.8-27b` from the original exercise. Groq model access can change, so check the current model catalog and your account if a request reports an unavailable model; the examples do not silently switch models.

## A few concepts to take away

- **List:** an ordered collection, such as `['apple', 'milk', 'rice']`.
- **Dictionary:** values organized under named keys, such as `{'name': 'Ada'}`.
- **System instruction:** guidance that shapes how the model responds.
- **Independent request:** a new call that does not automatically inherit an earlier call’s context.
- **Conversation:** an object that carries the earlier turns into a follow-up.
- **REST request:** a structured HTTP message; here, JSON carries the model and messages.
- **Transformer:** a neural network architecture that uses context and attention to process text.

## If something goes wrong

| Symptom | First thing to check |
| --- | --- |
| `GROQ_API_KEY is not set` | Load the key into this PowerShell session using the command above |
| `401` or unauthorized | Confirm the key is valid and active; never print it for debugging |
| `404` or model error | Check the model identifier and account availability |
| `429` or rate limit | Stop retrying and review current account limits |
| `ModuleNotFoundError` | Activate the intended `.venv` and install `requirements.txt` |
| Timeout or connection error | Check network access and try again later |

## Finish line

By the end of this lesson, you should be able to make a basic model request, explain why system prompts are repeated for independent calls, send an HTTP request yourself, and keep context in a multi-turn chat.

**Next experiment:** change one prompt, predict what the model will do, then run a single example and compare.
