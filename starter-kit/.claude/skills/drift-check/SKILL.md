---
name: drift-check
description: Review a diff or pull request in this repo for API drift, the out-of-date Anthropic SDK, Claude model and Gradio patterns that coding agents write from memory, plus secrets and broken traces. Use before opening or approving a pull request, or when the user asks to check for drift.
---

# Drift check

Review the changes since the branch or commit named here: $ARGUMENTS

If nothing is named, use `main`. Run `git diff --merge-base <that ref>` and read every changed Python
file in full, not only the hunks.

## Run the checks first

1. `uv run python scripts/check.py a3`: copy every FAIL line into the report.
2. `uv run pytest`: copy the last line.

Neither calls the API, so both are free.

## Then read for each of these

| # | Look for | Why it is wrong | The fix |
|---|---|---|---|
| D1 | `temperature=`, `top_p=`, `top_k=` | SDK 2 removed them: TypeError; sent another way, the API rejects them | Delete; steer with the prompt and `output_config={"effort": ...}` |
| D2 | A model id other than the `QUILLON_MODEL` default, or `claude-3...` | Retired or unapproved model | Read `QUILLON_MODEL`; default `claude-haiku-5-5` |
| D3 | `type="messages"` or `type="tuples"` in Gradio | Removed in Gradio 6 | Delete the argument |
| D4 | History content used as a string without `to_anthropic_messages()` | The browser sends lists of blocks | Go through the adapter |
| D5 | `response.content[0].text` | The first block can be thinking, not text | Use `stream.text_stream`, or filter blocks by `type == "text"` |
| D6 | No handling of `stop_reason` `max_tokens` or `refusal` | Truncated or refused replies look like answers | Handle both, as `core.py` does |
| D7 | A key, or `os.environ["ANTHROPIC_API_KEY"] = ...`, in code, tests or docs | Secrets in Git | Keys live in `.env` only |
| D8 | `start_as_current_span` around code that yields | Gradio streams each step in another thread: wrong parents, "Failed to detach context" | Start the span explicitly; make it current only around work with no yield |
| D9 | `register(...)` without `set_global_tracer_provider=False` | Gradio's HTTP requests flood Phoenix | Pass it, and hand the tracer to the core |
| D10 | Tests that call the real API | Cost, flakiness, a key in CI | Use the fake client in `tests/fakes.py` |
| D11 | Facts (part numbers, prices, versions) in code or prompts that are not in `world/help/` | Invented facts become the bot's facts | Take them from the help centre, or remove them |

## Report

For each finding: the check number, `file:line`, what is wrong in one sentence, and the fix. Then
list the checks you verified as clean. Do not edit files: the user decides what to change.
