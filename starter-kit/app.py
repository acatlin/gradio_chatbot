"""Quillon Espresso support chat (assignment 1): a streaming Gradio chat on the Claude Messages API.

Run:   uv run python app.py      (or: python app.py, with your virtual environment active)
Open:  http://127.0.0.1:7860

This file is a skeleton. a1-get-it-talking/README.md walks you through filling it in, by hand.
The tests in tests/test_app.py tell you when to_anthropic_messages() is right: uv run pytest
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import anthropic
import gradio as gr
from dotenv import load_dotenv

load_dotenv()  # copies each line of .env into os.environ; a variable that is already set wins

MODEL = os.environ.get("QUILLON_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 1024
HELP_DIR = Path(__file__).resolve().parent / "world" / "help"

# Step 2. Write the policy part of the system prompt from world/policies.md, in your own words.
POLICY = """TODO: who the assistant is, and the rules it keeps."""


def load_help_centre(folder: Path = HELP_DIR) -> str:
    """Step 2. Return every help article in world/help, each wrapped in a tag that names its file:

    <help_articles>
    <article file="HC-101.md">
    ...the article's text...
    </article>
    ...
    </help_articles>
    """
    raise NotImplementedError("Assignment 1, step 2")


def to_anthropic_messages(history: list[dict]) -> list[dict]:
    """Step 3. Turn Gradio's chat history into Messages API turns: {"role": ..., "content": "text"}.

    The browser sends each message's content as a list of blocks, [{"type": "text", "text": ...}],
    with extra keys such as "metadata"; gradio_client sends a plain string. tests/test_app.py has
    both shapes, and the other cases to handle.
    """
    raise NotImplementedError("Assignment 1, step 3")


client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment when it sends


def respond(message: str, history: list[dict]):
    """Step 4. Stream Claude's reply with client.messages.stream(...).

    Gradio shows each value you yield, so yield the whole reply so far, not each new piece.
    Step 5 adds what to do when the reply is cut short, refused, or fails.
    """
    raise NotImplementedError("Assignment 1, step 4")


def main() -> None:
    """Step 1 is already done for you: stop at once, with instructions, if there is no key."""
    if not os.environ.get("ANTHROPIC_API_KEY", "").strip():
        sys.exit("ANTHROPIC_API_KEY is not set. Copy .env.example to .env, paste your key, and run again.")
    gr.ChatInterface(
        respond,
        title="Quillon Espresso support",
        description="Ask about your Arc, Arc Pro, Duo, Mini or Mill 54. An invented company, for teaching.",
        api_name="chat",
    ).launch()


if __name__ == "__main__":
    main()
