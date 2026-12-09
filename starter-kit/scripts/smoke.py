"""Talk to your running app from a script, the way an evaluation will.

Start the app in one terminal (uv run python app.py), then in another:

    uv run python scripts/smoke.py
    uv run python scripts/smoke.py --url http://127.0.0.1:7861/

It holds a three-turn conversation through gradio_client and prints it. The third question can only
be answered from the first, so it shows whether your app sends the conversation history.
"""

from __future__ import annotations

import argparse
import sys

from gradio_client import Client

TURNS = [
    "Hi, I have a Quillon Duo.",
    "How often should I descale it? Our water is soft.",
    "Remind me: which machine did I say I have?",
]


def main() -> int:
    parser = argparse.ArgumentParser(description="A three-turn conversation with the running app.")
    parser.add_argument("--url", default="http://127.0.0.1:7860/")
    parser.add_argument("--api-name", default="/chat", help="the ChatInterface's api_name, with a slash")
    arguments = parser.parse_args()

    client = Client(arguments.url, verbose=False)  # one client is one session: it keeps the history
    replies = []
    for number, question in enumerate(TURNS, start=1):
        reply = client.predict(message=question, api_name=arguments.api_name)
        replies.append(reply)
        print(f"--- turn {number}\nYOU: {question}\nBOT: {reply}\n")

    remembered = "duo" in replies[-1].lower()
    print("Memory check:", "passed, the third reply names the Duo." if remembered else "FAILED, the third reply does not name the Duo.")
    return 0 if remembered else 1


if __name__ == "__main__":
    sys.exit(main())
