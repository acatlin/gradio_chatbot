# Assignment 2: seams and records

> The company in this assignment, Quillon Espresso, is invented for teaching.

**Half by hand, half with Claude Code. About 4 hours.** You turn assignment 1's single file into a
small package with three seams: a **core** that knows nothing about the user interface, a
**retriever** that the RAG module will replace, and a **record** of every turn that traces and
evals will read. You write the retriever by hand; Claude Code writes the core test-first while you
review each step.

Work on a branch: `git switch -c a2-seams`.

## The shape you are aiming for

```text
app.py                  the Gradio UI only: builds the bot, streams bot.reply_stream(...)
quillon_bot/
  messages.py           to_anthropic_messages(), moved from app.py
  retrieval.py          Passage, load_articles(), a keyword retriever
  prompts.py            the policy, and build_system_prompt(passages)
  records.py            TurnRecord, JsonlRecorder
  core.py               SupportBot(client, settings, retriever, recorder).reply_stream(message, history, conversation_id)
tests/
  fakes.py              a fake client: streams given text, remembers what it was asked
  test_messages.py  test_retrieval.py  test_core.py
```

## Steps

1. **Move the adapter (by hand).** Create `quillon_bot/messages.py`, move `to_anthropic_messages()`
   into it, and move its tests from `tests/test_app.py` to `tests/test_messages.py`. The
   help-centre tests stay where they are until step 5. *Check:* `uv run pytest` passes.
2. **Write the retriever (by hand).** In `quillon_bot/retrieval.py`: a frozen dataclass
   `Passage(id, title, text, score)`; `load_articles()`, which reads `world/help/HC-*.md` and its
   front matter; and a retriever that scores each article by the words it shares with the question
   and returns the best three. Keep error codes and part numbers such as `E07` and `QF-1` whole.
   *Check:* these questions find these articles first, as tests in `tests/test_retrieval.py`:

   | Question | First article |
   |---|---|
   | My Duo shows E07 | HC-303 |
   | Which water filter cartridge does the Mini take? | HC-502 |
   | How long is the warranty in Australia? | HC-401 |
   | What grind setting for espresso on the Mill 54? | HC-601 |
   | The display says E12 after a firmware update | HC-304 |

3. **The core, test-first, with Claude Code.** Start Claude Code in this folder and run
   `/mattpocock-skills:tdd`. Give it this list of behaviours for `SupportBot.reply_stream()`, and
   the rule that tests use a fake client and never the network:
   - it yields the reply as it grows, the whole text so far each time;
   - it sends the whole conversation, plus the new message, through `to_anthropic_messages()`;
   - it calls the retriever with the message, and puts the passages in the system prompt;
   - it sends the model and `max_tokens` from settings and `output_config={"effort": ...}`, and no
     sampling parameters;
   - `max_tokens` adds a note to the reply; `refusal` replaces it with a polite message that
     offers a person on the support team;
   - an `anthropic.APIError` becomes a friendly message, not an exception;
   - closing the generator early (the Stop button) closes the stream;
   - every turn, even a failed or stopped one, produces one `TurnRecord`.

   Read each test before you let it write the code that passes it. Reject at least one thing it
   proposes, and say why in `AI-LOG.md`.
4. **Records.** `TurnRecord` holds at least `conversation_id`, `turn`, `started_at`, `model`,
   `user_message`, `reply`, `retrieved_ids`, `stop_reason`, `input_tokens`, `output_tokens`,
   `latency_ms`, `request_id` and `error`. `JsonlRecorder` appends one line per turn to
   `runs/turns.jsonl`. By hand or with the agent: your choice, logged.
5. **A thin app.** `app.py` builds the bot and hands Gradio a function that streams
   `bot.reply_stream(...)`. Add `request: gr.Request` to that function and use
   `request.session_hash` as the conversation id. Then delete `tests/test_app.py`: the app no longer
   loads the whole help centre, and `tests/test_retrieval.py` covers the articles now.
6. **Look at the evidence.** Run `scripts/smoke.py` against this app, then ask it six questions
   of your own, including one follow-up such as *"And how do I fix it?"*. Load the records:
   `pd.read_json("runs/turns.jsonl", lines=True)`. Compare the smoke conversation's input tokens
   with your assignment 1 table, and find the turn where retrieval missed.
7. *Check:* `uv run python scripts/check.py a2` has no FAIL and nothing to finish.

## Hand in

Fill in `SUBMIT.md`, commit, push the branch, and merge it into `main` yourself.
