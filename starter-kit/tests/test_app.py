"""Tests for assignment 1. They run without a key and without the network: uv run pytest

Both history shapes below were captured from Gradio 6.33: the first from a browser, the second
from gradio_client. Your to_anthropic_messages() must turn either into the same Messages API turns.
"""

from app import load_help_centre, to_anthropic_messages

BROWSER_HISTORY = [
    {"role": "user", "metadata": None, "content": [{"text": "Hi", "type": "text"}], "options": None},
    {
        "role": "assistant",
        "metadata": None,
        "content": [{"text": "Hello! Which machine do you have?", "type": "text"}],
        "options": None,
    },
]
CLIENT_HISTORY = [
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello! Which machine do you have?"},
]
EXPECTED = [
    {"role": "user", "content": "Hi"},
    {"role": "assistant", "content": "Hello! Which machine do you have?"},
]


def test_browser_blocks_become_text_and_extra_keys_go():
    assert to_anthropic_messages(BROWSER_HISTORY) == EXPECTED


def test_client_strings_pass_through():
    assert to_anthropic_messages(CLIENT_HISTORY) == EXPECTED


def test_an_empty_history_gives_no_turns():
    assert to_anthropic_messages([]) == []


def test_file_blocks_are_skipped():
    history = [
        {"role": "user", "content": [{"type": "text", "text": "Here is the display:"}, {"type": "file", "file": {"path": "/tmp/photo.jpg"}}]},
    ]
    assert to_anthropic_messages(history) == [{"role": "user", "content": "Here is the display:"}]


def test_turns_with_no_text_are_dropped():
    history = [*CLIENT_HISTORY, {"role": "user", "content": "And the Mini?"}, {"role": "assistant", "content": ""}]
    assert to_anthropic_messages(history)[-1] == {"role": "user", "content": "And the Mini?"}


def test_two_user_turns_in_a_row_are_joined():
    history = [{"role": "user", "content": "E07?"}, {"role": "user", "content": "On my Duo."}]
    assert to_anthropic_messages(history) == [{"role": "user", "content": "E07?\n\nOn my Duo."}]


def test_a_greeting_before_the_first_user_turn_is_dropped():
    history = [{"role": "assistant", "content": "Hello! How can I help?"}, *CLIENT_HISTORY]
    assert to_anthropic_messages(history) == EXPECTED


def test_the_help_centre_holds_all_fifteen_articles():
    text = load_help_centre()
    assert text.startswith("<help_articles>") and text.rstrip().endswith("</help_articles>")
    assert text.count("<article ") == 15
    assert "QF-1" in text and "E07" in text
