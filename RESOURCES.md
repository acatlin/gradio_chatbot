# Resources

The curated sources for this module. Lessons draw their claims from here, not from memory. The
public version, with a trust note on every entry, is `resources.html`; this file is the working list
for whoever extends the module. Everything was opened and read on 9 December 2026.

## The Claude API

- [Working with the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages):
  statelessness ("By default, the Messages API is stateless, so you send the full conversation
  history with each request."), multi-turn, system prompts. Lesson 1.
- [Handling stop reasons](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons):
  the seven stop reasons; refusal arrives as a normal 200 response. Lesson 1.
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort): `output_config.effort`;
  Haiku 5.5 defaults to medium; `low` recommended for chat. Lessons 1 and 2.
- [Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming): `text_stream`,
  `get_final_message()`. Lesson 3.
- [Pricing](https://platform.claude.com/docs/en/about-claude/pricing): Haiku 5.5 $0.10 / $0.50 per
  million tokens up to 100,000-token prompts, five times above; no free tier. Lesson 2.
- [Errors](https://platform.claude.com/docs/en/api/errors): status codes and types; `request-id`.
  Lessons 1 and 2.
- [API versions](https://platform.claude.com/docs/en/api/versioning): SDK 2 sends `2026-10-21`, under
  which "A request that sends any of them [`temperature`, `top_p`, `top_k`] returns a 400 error on
  every model." Lesson 1, the kit's checker and `/drift-check`.
- [Workspaces](https://platform.claude.com/docs/en/manage-claude/workspaces): keys scoped to a
  workspace; workspace spend limits. Lesson 2.
- [Get started](https://platform.claude.com/docs/en/get-started): CLI sign-in recommended for local
  development; API key as the alternative. Lesson 2.

## Claude Code and skills

- [Authentication](https://code.claude.com/docs/en/authentication): credential order; an API key in
  the environment is used once approved, even with a subscription; after a `/login` expires,
  requests can use another saved credential, such as an `ant auth login` profile, "billed to its
  organization". Lesson 2.
- [Permissions](https://code.claude.com/docs/en/permissions): what deny rules cover, and what they
  do not (a script's own file access). Lesson 2.
- [Skills](https://code.claude.com/docs/en/skills): `/plugin-name:skill-name`; a bare name works
  unless another command uses it; `disable-model-invocation`; `$ARGUMENTS`. Lesson 5.
- [Matt Pocock, skills](https://github.com/mattpocock/skills): grill-me, grill-with-docs, to-spec,
  to-tickets, tdd, implement, code-review, pr, setup-matt-pocock-skills. Install with
  `claude plugin install mattpocock-skills@claude-plugins-official`. Lesson 5.

## Gradio

- [How to create a chatbot fast](https://www.gradio.app/guides/creating-a-chatbot-fast): the chat
  function, history, streaming by yield. Lesson 3.
- [Python client](https://www.gradio.app/guides/getting-started-with-the-python-client): `predict`,
  `submit`. Lesson 3.
- [gr.Request](https://www.gradio.app/docs/gradio/request): `session_hash`, "unique for each page
  load". Lesson 3.

## Tracing and evaluation

- [OpenTelemetry Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/). Lesson 4.
- [OpenInference semantic conventions](https://github.com/Arize-ai/openinference/blob/main/spec/attributes/semantic-conventions.md)
  (moved from `spec/semantic_conventions.md`). Lesson 4.
- [Phoenix sessions](https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing/setup-sessions). Lesson 4.
- [Phoenix evaluations](https://arize.com/docs/phoenix/evaluation/llm-evals). Lesson 5, Looking ahead.
- [Phoenix with Docker](https://arize.com/docs/phoenix/self-hosting/deployment-options/docker). Assignment 3.

## Papers and books

- Lewis et al., 2020, [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).
- Edge et al., 2024, [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130).
- Michael Feathers, *Working Effectively with Legacy Code* (2004),
  [the seam model, excerpt](https://www.informit.com/articles/article.aspx?p=359417&seqNum=2).

## Verified by running code (not from a page)

- SDK 2.18: no `temperature`, `top_p`, `top_k` (TypeError before any request); `max_retries` 2;
  retries on 408, 409, 429 and 5xx; `MessageStream.request_id`; no key gives a TypeError on the
  first request.
- Gradio 6.33: `ChatInterface(type=...)` raises TypeError; browser history content is a list of
  blocks with `metadata` and `options`; `gradio_client` history content is a string; the default
  API name is the function's name.
- Tracing: a span current across a `yield` in a Gradio stream logs "Failed to detach context" and
  misparents later spans; FastAPI 0.166 traces requests through the global provider, so
  `register(set_global_tracer_provider=False)` is needed.
