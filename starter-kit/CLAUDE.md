# Quillon Espresso support bot

A Claude support chatbot in Gradio, for an invented espresso-machine company. A course project:
later modules add retrieval (RAG, then GraphRAG) and evaluate it with traces in Arize Phoenix.

## Commands

- Install: `uv sync` (add `--group trace` for assignment 3)
- Tests: `uv run pytest`. They use a fake client: no key, no network, no cost.
- Checks: `uv run python scripts/check.py a1` (or `a2`, `a3`). Run them before you say a task is done.
- Run the app: `uv run python app.py`, then http://127.0.0.1:7860. This calls the API and costs money.

## Rules for the code

- Model: read it from `QUILLON_MODEL`; the default is `claude-haiku-5-5`. Never hard-code another id.
- Anthropic SDK 2.x: never pass `temperature`, `top_p` or `top_k`. The SDK removed them and the
  API rejects them. Steer the model with the system prompt and `output_config={"effort": ...}`.
- Stream replies with `client.messages.stream(...)`, and read `stop_reason` from the final message:
  handle `max_tokens` and `refusal`.
- Gradio 6: `gr.ChatInterface(fn, ...)` has no `type` argument. History content arrives as a list
  of blocks from the browser and as a string from `gradio_client`; always go through
  `to_anthropic_messages()`.
- Keep the core free of Gradio, and pass the client in, so tests can pass a fake.
- Tracing (assignment 3): never keep a span current across a `yield`; Gradio runs each step of a
  stream in another thread. Call `register()` with `set_global_tracer_provider=False`.

## Secrets

- The key is in `.env`, which is gitignored. Never read or print the key yourself, with a file
  tool, a shell command, a script or a test. `.claude/settings.json` blocks file tools and commands
  such as `cat`, but not a script that opens the file, so there the rule is yours to keep. The app
  loading it with `load_dotenv()` is fine. If a key is missing, ask the user to add it to `.env`.
- Never write a key, or anything that looks like one, into a file, a test, a commit or a message.

## Facts

The help centre in `world/help/` is the only source of facts about the company. Do not invent part
numbers, prices or firmware versions in code, tests or prompts. `world/policies.md` is the policy.
