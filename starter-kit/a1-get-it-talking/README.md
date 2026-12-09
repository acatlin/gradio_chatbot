# Assignment 1: get it talking

> The company in this assignment, Quillon Espresso, is invented for teaching.

**By hand. About 3 hours.** You build a streaming support chat for Quillon Espresso: Gradio in front,
Claude Haiku 5.5 behind, the key in `.env`, and the whole help centre in the system prompt. You
write the code yourself. You may ask Claude Code or the tutor to *explain* an error, a concept or a
line of the docs, but not to write these functions. Note any agent use in `AI-LOG.md`.

Why by hand: assignments 2 and 3 hand more and more of the code to an agent. You can only review
that code if you have written the plain version once and know what each line is for.

## Before you start

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then, in this folder,
   run `uv sync`. (With pip instead: see `requirements.txt`.)
2. Create an API key in the [Claude Console](https://platform.claude.com/settings/keys). A Pro
   plan does not include API credits: you need credits on the Console account. Put the key in a
   workspace with a monthly spend limit; this assignment costs a few cents.
3. Copy `.env.example` to `.env` and paste the key after `ANTHROPIC_API_KEY=`. Do not paste it
   anywhere else: not in code, not in a chat, not in your shell profile.
4. Check that Claude Code still uses your subscription: in a Claude Code session, run `/status`.
   If it shows an API key, you have exported the key in your shell; remove it from there.
5. Run `uv run python scripts/check.py a1`. Every line should be PASS or TO FINISH.

## Steps

Each step has a check. Do not move on until it passes.

1. **The key check (done for you).** Read `main()` in `app.py`. Run `uv run python app.py` with
   `.env` renamed, and read the message. Rename it back. *Check:* you can say why the app checks
   at start-up, and what error the SDK would raise at the first message otherwise.
2. **The system prompt.** Write `POLICY` from `world/policies.md`, in your own words, keeping the
   numbers so a reviewer can trace each rule. Write `load_help_centre()`, and build
   `SYSTEM_PROMPT = POLICY + help centre`. *Check:* `uv run pytest -k help_centre` passes.
3. **The history adapter.** Write `to_anthropic_messages()`. *Check:* `uv run pytest` passes all
   of `tests/test_app.py`.
4. **Streaming.** Write `respond()` with `client.messages.stream(...)`: model from `MODEL`,
   `max_tokens=MAX_TOKENS`, `system=SYSTEM_PROMPT`, the adapted history plus the new message, and
   `output_config={"effort": "low"}`. Yield the whole reply so far each time. Do not pass
   `temperature`. *Check:* replies appear word by word in the browser.
5. **When it goes wrong.** After the stream, read `stream.get_final_message()`: print `stop_reason`
   and `usage` to the terminal; add a note when `stop_reason` is `max_tokens`, and when it is
   `refusal`, a polite reply that offers a person on the support team (policy rule 8). Catch `anthropic.RateLimitError`, `anthropic.APIConnectionError` and
   `anthropic.APIError`, and show a friendly message. *Check:* set `MAX_TOKENS = 20` for a moment
   and see the note; put a wrong key in `.env` for a moment and see the message, not a traceback.
6. **Talk to it from a script.** With the app running, run `uv run python scripts/smoke.py`.
   *Check:* the memory check passes. Now see the two shapes of history for yourself: add
   `print(history)` as the first line of `respond()`, restart the app, send two messages from the
   browser, and run the smoke script again. Copy one history of each shape into `SUBMIT.md`, then
   remove the print. Finally, `uv run python scripts/check.py a1`: no FAIL.
7. **Measure.** From the `usage` lines in your terminal, make a table of input and output tokens
   for each turn of the smoke conversation, and its cost at the
   [current Haiku 5.5 prices](https://platform.claude.com/docs/en/about-claude/pricing).

## Hand in

Fill in `SUBMIT.md` in this folder, commit, and push to your repository. `RUBRIC.md` shows how it
is marked.
