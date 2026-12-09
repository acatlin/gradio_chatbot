# A Claude chatbot in Gradio

A short module for graduate students who build products for customers with coding agents: five
short lessons, three assignments of rising difficulty on one invented company, done by hand and
with Claude Code and Matt Pocock's skills, an AI tutor prompt for twelve concepts, and an annotated
list of sources.

**The site:** https://acatlin.github.io/gradio_chatbot/

The module's argument, in one line: build the chatbot by hand once, so that you can direct an agent
to extend it and review what it builds with evidence: tests, traces and a golden run.

It is the backbone of the evaluation part of a larger course. Students build a Claude support
chatbot in Gradio, connected with an API key, with three seams (retrieval, turn records, traces)
that later modules use for RAG, GraphRAG and evaluation in Arize Phoenix.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Home page: the plan for before, during and after class |
| `lessons/` | Five lessons. Each has one win, cited sources, an exercise where you write before you see an answer, and a quiz |
| `assignments.html` | Three assignments on one invented company, with their rubrics |
| `starter-kit/` | The folder students work in: the invented company's help centre, policy and golden questions, an app skeleton, tests, a checker, and rules and skills for Claude Code |
| `tutor.html` | A prompt that turns an AI assistant into a tutor for one of twelve concepts |
| `resources.html` | The sources behind the module, with a note on how far to trust each |
| `reference/` | A glossary, a one-page cheat sheet, and a page on what comes next (RAG, GraphRAG, evaluation) |
| `assets/`, `src/` | One shared stylesheet, and the TypeScript behind the quizzes and exercises |
| `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/` | The teaching workspace: why the module exists, its sources, and how to extend it |

Worked solutions, the lecture deck and the demonstration scripts are not in this repository.

## For students

Start at the site. The assignments page has the kit as a download; unzip it, run `uv sync`, put an
API key in `.env`, open the folder in Claude Code, and read its `README.md`.

Three rules hold throughout:

1. The key lives in `.env`, which Git ignores and Claude Code is denied. Never in code, a shell
   profile, a commit or a chat.
2. Tests never call the API. The core takes its client as an argument, so tests pass a fake.
3. An agent's pull request is reviewed with evidence: the tests, the checker, a trace and the golden
   run, not a green tick alone.

The kit needs Python 3.11 to 3.15 (uv fetches one), an Anthropic API key, and, for assignment 3,
Arize Phoenix, run in its own environment with `uvx --from arize-phoenix phoenix serve`.

## Building and testing

Needs Node 24 or later. The kit's tests in CI also need Python 3.11 or later.

```sh
npm ci
npm run check        # type-check, build, unit and content tests, HTML validation, internal links
npm run serve        # the built site at http://localhost:4173
npm run check:links  # every external link (slow; run before a release)
```

What the tests hold in place:

- every lesson states its one win, cites at least five sources, recommends a primary source, points
  to the tutor, ends with a quiz, and links to the glossary and its neighbours;
- every quiz question has four options with the same number of words and nearly the same length;
- the rubrics on the assignments page match the ones in the kit;
- the kit ships no `.env`, no key and no solutions; its help centre and golden questions hang
  together;
- the kit's checker passes an untouched kit and fails a removed SDK parameter, a removed Gradio
  argument, a key-shaped string, an unignored `.env`, a span kept across a `yield`, and a global
  tracer provider;
- every internal link and anchor resolves.

GitHub Actions runs the same checks on each pull request and publishes the site from `main`.

## Versions

Checked on 9 December 2026: anthropic 2.18, gradio 6.33, FastAPI 0.166, arize-phoenix-otel 0.17.3,
openinference-instrumentation-anthropic 3.4, Phoenix 22.2. The Phoenix server package pins
`anthropic<2`, so it cannot share an environment with the app; the kit runs it with `uvx`.

## Sources

Every claim about an API, a library or a price links to the official documentation it came from,
and the [resources page](https://acatlin.github.io/gradio_chatbot/resources.html) lists them with
notes. The companies and people in the examples are invented, and each page says so.

## Reuse

No open licence has been applied yet. Until one is, please link to the site rather than copying it.
The design system is shared with the module's sibling sites.
