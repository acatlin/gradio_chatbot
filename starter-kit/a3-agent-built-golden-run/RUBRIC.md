# Assignment 3 rubric

| Criterion | Points | Full marks when |
|---|---|---|
| **Directing the agent** | 20 | The grilling, the spec and the tickets are on GitHub, the spec carries every acceptance criterion, and `AI-LOG.md` follows the session. |
| **Traces** | 20 | One trace per turn with the turn, retriever and LLM spans nested, a session id, no HTTP spans, and a screenshot that shows it. |
| **Golden run** | 20 | All seventeen questions run through the core; results, summary, checks, retrieval hits and cost; tests with the fake client. |
| **Pull request review** | 20 | `PR-REVIEW.md` gives findings with file and line, applies the drift checklist, cites evidence, and the fixes were made before merging. |
| **Failure analysis** | 15 | Two failing golden questions, each placed as a retrieval, prompt, model or check problem, with evidence from its trace. |
| **Hygiene** | 5 | `scripts/check.py a3` has no FAIL, no key anywhere, and the tests run without a network. |
