# Notes

Working notes for whoever teaches from, or extends, this workspace. See `MISSION.md` for the why.

## Who the learners are

- Graduate students doing agentic, customer-focused work. Strong on code and data; they have Claude
  Code. They may never have called an LLM API directly or built a Gradio app.
- The site is written to the student ("you"). Instructor-only material lives in `instructor/`,
  which Git ignores and which is never published.

## Teaching decisions

- **One argument.** Build it by hand once, so that you can direct an agent and review its work with
  evidence. Assignment 1 is by hand; 2 is half and half; 3 is mostly agentic, and its main
  deliverable is the student's review of the agent's pull request.
- **Verified, dated, versioned.** Each API or library claim was checked by running the code (SDK
  2.18, Gradio 6.33) or against the official page, on 9 December 2026. `instructor/research/`
  holds the log and the exact quotes. When a library moves, re-run the probes before editing a
  lesson.
- **Drift is content.** The patterns agents write from older code (sampling parameters, Gradio's
  `type=`, `content[0].text`, spans across `yield`, a global tracer provider) are taught in the
  lessons, enforced by the kit's checker, and reviewed by its `/drift-check` skill.
- **Seams for the later modules.** Retrieval, records and traces are built now, so that RAG,
  GraphRAG and evaluation replace what is behind a seam and never start with a rewrite.
- **Keys.** A workspace with a spend limit, `.env`, `.gitignore`, a Claude Code deny rule. Never in
  the shell profile: Claude Code prefers an API key in the environment to a subscription.
- **Phoenix runs apart.** The Phoenix server pins `anthropic<2`; run it with `uvx`. The kit's
  `trace` group holds only the packages that send traces.
- **Separate problems.** The lessons use Saltmere Ferries, the demonstrations Velorie Cycles, the
  assignments Quillon Espresso, and the tutor's practice cases other invented businesses, so that
  watching one does not give away another.
- **One glossary.** Terms follow `reference/glossary.html` everywhere. A new term needs an entry.
- **Retrieval over re-reading.** Each lesson ends with a quiz whose last two questions come from
  earlier lessons, and has one exercise where the learner writes before seeing a worked answer.
- **Fair quizzes.** Within a question every option has the same number of words, and lengths stay
  within 12 characters. `tests/content.test.ts` enforces this.

## Conventions

- Lessons: `lessons/000N-dash-case.html`, four to six in total (a test enforces the count).
- Shared look: `assets/css/course.css`, the same design system as the sibling sites. No inline
  `<style>` and no `style=""` attributes.
- Interactive pieces are TypeScript in `src/`, bundled to one script so that pages open from disk.
- British spelling in running text; quotations keep the spelling of the original.
- Invented people have first names only. Every page says its examples are invented.

## The kit

- `starter-kit/` is zipped into `downloads/support-bot-kit.zip` by the build. A real `.env` is never
  included; `.env.example` is.
- `scripts/check.py` is standard-library Python. It must pass an untouched kit (no FAIL) and fail
  each pattern in `tests/kit.test.ts`. Add a test whenever you add a guard.
- The kit's tests use a fake client and never call the API.
- Reference solutions are in `instructor/assignment-solutions/a1` to `a3`; their tests pass with the
  kit's dependencies (8, 29 and 38 tests).

## Adding a lesson

Copy `lessons/0001-anatomy-of-a-turn.html`. Keep: the progress bar, eyebrow, one `h1`, lede, the
win box, sections with ids, an in-your-language box, one reveal exercise, the source box, the
tutor box, a quiz of at least four questions, the meta line, the pager. Update the nav-free parts
only; the navigation must stay identical on every page.
