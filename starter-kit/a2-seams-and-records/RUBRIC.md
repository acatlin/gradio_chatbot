# Assignment 2 rubric

| Criterion | Points | Full marks when |
|---|---|---|
| **Core and seams** | 25 | The core imports no Gradio and makes no client; the client, retriever and recorder are passed in; `app.py` only builds the UI. |
| **Tests** | 25 | At least eight tests that use the fake client, cover the error, refusal, cut-short and Stop paths, and all pass with no network. |
| **Retrieval seam** | 15 | A `Passage` type, a keyword retriever written by hand, and the five expected-first cases pass. |
| **Turn records** | 15 | One JSON line per turn with every required field, including failed and stopped turns. |
| **Evidence** | 10 | Input tokens compared with assignment 1 from the records, and one retrieval miss explained. |
| **Working with the agent** | 10 | `AI-LOG.md` covers the TDD session, with at least one proposal you rejected or changed, and why. |
