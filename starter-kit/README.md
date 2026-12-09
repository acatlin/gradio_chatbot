# Support bot kit

> Quillon Espresso, its products, people and policies are invented for teaching. Any resemblance
> to a real company is accidental.

The starter kit for *A Claude chatbot in Gradio*. You build a Claude support chatbot for
Quillon Espresso, which makes home espresso machines: a Gradio chat in front, the Claude Messages
API behind, and seams that later modules use to add retrieval (RAG, then GraphRAG) and to evaluate
it with traces in Arize Phoenix.

## Set up once

1. **Python and uv.** Install [uv](https://docs.astral.sh/uv/getting-started/installation/). In
   this folder, run `uv sync`. uv installs a suitable Python (3.11 to 3.15) if you need one.
   *With pip instead:* make a virtual environment and `pip install -r requirements.txt`; then
   type `python` where these instructions say `uv run python`.
2. **A key.** Create an API key in the [Claude Console](https://platform.claude.com/settings/keys),
   in a workspace with a monthly spend limit. Your Claude subscription and the API are billed
   separately: a Pro plan includes no API credits. The whole module costs well under a dollar
   with Claude Haiku 5.5.
3. **Keep it in `.env`.** Copy `.env.example` to `.env` and paste the key after
   `ANTHROPIC_API_KEY=`. Git ignores `.env`. `.claude/settings.json` keeps it from Claude Code's
   file tools and from shell commands such as `cat`; a script that opens the file itself can still
   read it, which is how your app gets the key. Do not export the key in your shell: Claude Code
   would offer to use it, and bill your coding sessions to the API instead of your subscription.
4. **A repository.** Assignments 2 and 3 work on branches, and assignment 3's skills open issues
   and a pull request, so put the kit under Git and on GitHub now. Run `git init` and then
   `git status`: `.env` must not be listed. Then `git add -A` and
   `git commit -m "Start from the kit"`. With the [GitHub CLI](https://cli.github.com/) signed in
   (`gh auth login`), `gh repo create quillon-support-bot --private --source=. --push` makes a
   private repository and pushes to it.
5. **Check.** `uv run pytest` runs assignment 1's tests. They fail until you write its functions,
   which is expected. `uv run python scripts/check.py a1` lists what to do.

## What is here

| Path | What it is |
|---|---|
| `app.py` | The skeleton you fill in for assignment 1 |
| `tests/test_app.py` | Tests for assignment 1's functions. They never call the API. |
| `world/` | The invented company: help centre, policy, golden questions. Read `world/README.md`. |
| `a1-get-it-talking/` | Assignment 1, by hand: a streaming chat with the key in `.env` |
| `a2-seams-and-records/` | Assignment 2, with an agent: a testable core, a retrieval seam, turn records |
| `a3-agent-built-golden-run/` | Assignment 3, agentic: traces in Phoenix and a golden run, reviewed as a pull request |
| `scripts/check.py` | `python scripts/check.py a1` (or `a2`, `a3`): your progress, and guards against common agent mistakes |
| `scripts/smoke.py` | A three-turn conversation with your running app, through `gradio_client` |
| `CLAUDE.md` | The rules Claude Code follows in this repository |
| `.claude/skills/tutor` | `/tutor <concept>`: a tutor that asks before it tells |
| `.claude/skills/drift-check` | `/drift-check main`: review a diff for out-of-date API patterns, secrets and broken traces |
| `AI-LOG.md` | Your log of what agents did for you |

## Costs, and what is free

The tests and the checks never call the API, so they cost nothing. Running the app, the smoke
script and the golden run do. At the prices on 9 December 2026, and at roughly four characters to
a token, a turn with the whole help centre in the prompt costs about a twentieth of a cent with
Claude Haiku 5.5, and a full golden run, with three articles a question, less than a cent. These are
estimates: the golden runner prints its own from the real token counts. Check the
[pricing page](https://platform.claude.com/docs/en/about-claude/pricing) and your Console's usage
page rather than trusting them.

## Using it with Claude Code

Start `claude` in this folder. It reads `CLAUDE.md`. The project's settings let it run the tests
and the checks without asking, ask you before anything that calls the API or pushes, and keep
`.env` from its file tools and from commands such as `cat`. Install Matt Pocock's skills for
assignments 2 and 3:

```text
claude plugin install mattpocock-skills@claude-plugins-official
```
