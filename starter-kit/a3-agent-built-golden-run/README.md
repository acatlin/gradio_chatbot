# Assignment 3: an agent-built golden run, with traces

> The company in this assignment, Quillon Espresso, is invented for teaching.

**Mostly agentic. About 5 hours.** Claude Code builds two things for you, and you direct and review
it: **tracing** of every turn to Arize Phoenix, and a **golden run** that asks the seventeen
questions in `world/golden-questions.jsonl` and checks the answers. The work arrives as a pull
request. Your main deliverable is your review of it.

This is the bridge to the evaluation module: there you will add judges to the same runner and read
the same traces. Build it so that it is easy to extend.

## Before you start

1. `uv sync --group trace` adds the packages that *send* traces. The Phoenix server that *receives*
   them runs in its own environment, because it needs an older Anthropic SDK than this app: in a
   second terminal, run `uvx --from arize-phoenix phoenix serve` and open http://localhost:6006.
   (With Docker instead: `docker run -p 6006:6006 -p 4317:4317 -i -t arizephoenix/phoenix:latest`.
   With pip instead of uv: `pip install "arize-phoenix-otel>=0.17.3"
   "openinference-instrumentation-anthropic>=3.4"`.)
2. Install Matt Pocock's skills if you have not:
   `claude plugin install mattpocock-skills@claude-plugins-official`.
3. Your repository is on GitHub (set-up step 4 in the kit's README), and `gh auth status` shows
   you signed in: the skills open the issues and the pull request through `gh`.

## Steps

Work on a branch, so the agent's commits arrive as a pull request: `git switch -c a3-golden-run`.

1. **Set up the skills.** In Claude Code, run `/mattpocock-skills:setup-matt-pocock-skills` once.
   Choose GitHub as the issue tracker.
2. **Be grilled.** Run `/mattpocock-skills:grill-with-docs` and give it the brief: *"Add tracing to
   Phoenix and a golden-question runner to the support bot."* Answer its questions with the
   acceptance criteria below. Push back when it proposes something the criteria rule out.
3. **Spec and tickets.** `/mattpocock-skills:to-spec` turns the conversation into a GitHub issue.
   `/mattpocock-skills:to-tickets` breaks it into two or three tickets. Read both; edit them on
   GitHub if they miss a criterion.
4. **Build.** `/mattpocock-skills:implement` with the spec's issue number. It works test-first and
   ends with a two-axis code review. Answer its questions; do not write the code yourself.
5. **Open the pull request.** Ask Claude Code to open a PR for the branch. Its `pr` skill shapes the
   description.
6. **Review it.** Run `/drift-check main`. Then read the diff yourself, run
   `uv run python -m evals.run_golden --trace`, open one trace in Phoenix, and check every
   criterion below against what you see. Write `PR-REVIEW.md`. Ask the agent for the changes you
   need, in the PR or in the session, until you would approve it. Then merge.
7. *Check:* `uv run python scripts/check.py a3` has no FAIL and nothing to finish.

## Acceptance criteria

Tracing:

- `quillon_bot/tracing.py` sets up Phoenix with `register(..., set_global_tracer_provider=False)`
  and gives the core its tracer. Gradio's own HTTP requests must not appear in Phoenix.
- One trace per turn: a root span for the turn (kind CHAIN, with `session.id`, the message as
  input and the reply as output), a retriever span listing each passage's id, text and score, and
  the LLM span from the instrumented SDK, all in the same trace.
- No span stays current across a `yield`: there must be no *Failed to detach context* in the log.
- The Anthropic client is created with `open_telemetry=False`, so each call has one LLM span.
- `uv run python app.py --trace` turns tracing on; without the flag, nothing is sent.

The golden run:

- `uv run python -m evals.run_golden` runs every question through the core (not the UI), each in
  a new conversation, and `--only g04 g05` runs some. `--trace` sends the turns to Phoenix.
- Each answer is checked against `must_mention` and `must_not_mention` (groups of alternatives
  separated by `|`, ignoring case), and retrieval is checked against `sources`.
- It writes `runs/<run id>/results.jsonl` and a `summary.md` table, with the pass count, the
  retrieval hit count, the tokens and an estimated cost.
- Tests cover the checks and the runner with the fake client. No test calls the API.

## Hand in

`PR-REVIEW.md` and `SUBMIT.md` in this folder, the merged PR, and a complete run in `runs/` (commit
that one run: remove `runs/` from `.gitignore` for it, or copy it into this folder).
