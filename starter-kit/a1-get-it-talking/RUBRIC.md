# Assignment 1 rubric

| Criterion | Points | Full marks when |
|---|---|---|
| **Runs and streams** | 25 | The app starts, stops at once with a clear message when the key is missing, streams replies, and the smoke script's memory check passes. |
| **History adapter** | 20 | Every test in `tests/test_app.py` passes, and SUBMIT.md shows the two history shapes you saw. |
| **System prompt** | 15 | Each policy rule is there, numbered, in your words; the help centre is loaded; answers stay in scope. |
| **Failure handling** | 15 | `max_tokens`, `refusal` and API errors each produce a friendly message; nothing reaches the user as a traceback. |
| **Secrets hygiene** | 10 | The key is only in `.env`; `scripts/check.py a1` has no FAIL; the key never appears in the repository's history. |
| **Measurement and reflection** | 15 | A token and cost table from real `usage` numbers, why input grows each turn, and one honest failure. |

Partial marks are given within each criterion. A key committed to the repository at any point
scores 0 for secrets hygiene, even if a later commit removed it: rotate it in the Console.
