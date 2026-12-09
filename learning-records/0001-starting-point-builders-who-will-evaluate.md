# Starting point: students who build with agents and will evaluate what the agents build

The learners are graduate students doing agentic, customer-focused work. They have Claude Code and
are strong on code and data. This module is the first of the evaluation part of their course: they
will extend one chatbot with RAG and GraphRAG and evaluate it with traces in Arize Phoenix, while a
coding agent writes most of the code and opens the pull requests.

## Implications
- Many will never have called an LLM API directly, so the module starts from one request and one
  reply, and builds the chat loop on top of it.
- Expect two reflexes. The first is to let the agent build everything and trust a green check. The
  second is to accept the agent's library code because it looks right. Assignment 1 is by hand to
  make the plain version known; lessons 1, 3, 4 and 5 teach the drift patterns by name.
- Lean on what they know: a turn as a function call with state passed in, cost as a formula,
  dependency injection, fixtures, held-out evaluation, lineage. Say where each analogy breaks.
- No evidence of learning yet. The next records should come from the assignments: which drift
  patterns students catch in their own pull-request reviews, whether their tests check behaviour or
  restate the code, and how they place golden-run failures.
