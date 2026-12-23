
import json
import os
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


# Configuration
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")

TIMEOUT = 180
CONTEXT_SIZE = 4096
MAX_TOKENS = 700


def ask(role, prompt, history=None, schema=None):

    if not isinstance(prompt, str) or not prompt.strip():
        print("Error: Prompt cannot be empty.")
        return ""

    if not isinstance(role, str) or not role.strip():
        print("Error: System role cannot be empty.")
        return ""

    if history is None:
        history = []

    if not isinstance(history, (list, tuple)):
        print("Error: History must be a list or tuple.")
        return ""

    messages = [
        {"role": "system", "content": role}
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": prompt
    })

    data = {
        "model": MODEL,
        "stream": False,
        "messages": messages,
        "options": {
            "num_ctx": CONTEXT_SIZE,
            "num_predict": MAX_TOKENS,
            "temperature": 0 if schema else 0.4,
            "top_p": 0.9,
            "repeat_penalty": 1.15
        }
    }

    if schema:
        data["format"] = schema

    request = Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    print(f"Using model: {MODEL}")
    print("Thinking...")

    start_time = time.time()

    try:
        with urlopen(request, timeout=TIMEOUT) as response:
            result = json.load(response)

        answer = result.get("message", {}).get("content", "").strip()

        if not answer:
            print("Error: Model returned an empty response.")
            return ""

        if result.get("done_reason") == "length":
            print("Warning: Response reached the token limit.")

        elapsed = time.time() - start_time

        print(f"Response generated in {elapsed:.2f} seconds.")

        return answer

    except HTTPError as error:
        print(f"Ollama HTTP Error: {error.code}")
        print(error.read().decode("utf-8", errors="replace"))

    except URLError as error:
        print("Connection Error: Cannot connect to Ollama.")
        print("Make sure Ollama is running.")
        print("Details:", error.reason)

    except TimeoutError:
        print("Error: Request timed out.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON response from Ollama.")

    except (OSError, ValueError, TypeError, AttributeError) as error:
        print(f"Unexpected Error: {error}")

    return ""


if __name__ == "__main__":

    response = ask(
        role="You are a helpful AI assistant. Keep answers brief.",
        prompt="Say hello to the class."
    )

    if response:
        print("\nAI Response:")
        print(response)
    else:
        print("\nFailed to generate a response.")
