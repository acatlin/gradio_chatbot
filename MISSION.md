# Mission: a Claude chatbot in Gradio, as the backbone of an evaluation course

## Why
Students in a course on agentic coding will spend its evaluation part extending one chatbot with
retrieval (RAG, then GraphRAG) and evaluating it with traces in Arize Phoenix, mostly with a coding
agent writing the code and the pull requests. They can only judge that work if they know what a
chat turn is, where the key lives and what it costs, what Gradio hands their function, where the
seams are, and what a trace should contain. This module gives them that, in one 60-minute class,
four demonstrations and three assignments of rising difficulty, done by hand and with Claude Code.

## Success looks like
- A student can write the request a chat app sends on any turn, and read the reply's content
  blocks, stop reason and usage.
- A student keeps a key out of Git and away from their agent, and prices a conversation and an
  evaluation before running them.
- A student builds a streaming Gradio 6 chat that handles both shapes of history, the two stop
  reasons that matter, and API errors, and drives it from a script.
- A student splits the bot into a thin interface and a core with its client passed in, with seams
  for retrieval, records and traces, and tests every path with no network.
- A student directs Claude Code from a plan to a pull request with Matt Pocock's skills, writes
  acceptance criteria a reviewer can check, and reviews the pull request with tests, a trace and a
  golden run.
- The instructor can deliver the class from the deck and run sheet, run four demonstrations with
  fallbacks, and hand out three assignments that each have a worked, step-by-step solution.

## Constraints
- One 60-minute class, including the demonstrations.
- Students have Claude Code and an Anthropic API key with a spend limit. The default model is Claude
  Haiku 5.5, read from an environment variable.
- The site is public on GitHub Pages; the deck, the demonstration scripts and the worked solutions
  stay in `instructor/`, which Git ignores.
- Every claim about an API, library or price is checked against official documentation or by
  running the code, and dated.
- No instructor, institution or course names on the public site; examples use invented companies.

## Out of scope
- Retrieval with embeddings, GraphRAG and LLM-as-judge evaluation: previewed here, taught in the
  modules that follow.
- Deployment to a public host, authentication of end users, and production monitoring.
- Prompt engineering beyond a policy-bearing system prompt.
