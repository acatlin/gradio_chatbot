/**
 * The student kit: its invented help centre hangs together, it ships no secrets and no answers,
 * and its checker passes an untouched kit while catching the mistakes agents make. The Python
 * checks are skipped where Python 3.11 or later is not installed; CI has it.
 */
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, it } from "node:test";
import { STARTER_KIT_DIR, posixRelative, walk } from "../scripts/site-files.ts";

const GENERATED = /(^|\/)(out|runs|__pycache__|\.venv|\.pytest_cache|\.gradio)\/|\.pyc$/u;
const kitFiles = walk(STARTER_KIT_DIR)
  .map((file) => ({ file, name: posixRelative(STARTER_KIT_DIR, file) }))
  .filter(({ name }) => !GENERATED.test(name));
// Git for Windows checks text out with CRLF by default; these tests are about content, not line endings.
const lf = (body: string): string => body.replace(/\r\n/gu, "\n");
const text = (name: string): string => lf(readFileSync(join(STARTER_KIT_DIR, name), "utf8"));

const FOLDERS = ["a1-get-it-talking", "a2-seams-and-records", "a3-agent-built-golden-run"] as const;

function findPython(): string | undefined {
  for (const candidate of [process.env["PYTHON"], "python3", "python"]) {
    if (candidate === undefined || candidate === "") {
      continue;
    }
    const probe = spawnSync(candidate, ["--version"], { encoding: "utf8" });
    if (probe.status === 0 && /Python 3\.(?:1[1-9]|[2-9]\d)/u.test(`${probe.stdout}${probe.stderr}`)) {
      return candidate;
    }
  }
  return undefined;
}

const python = findPython();
const needsPython = python === undefined ? "Python 3.11 or later was not found" : false;

function check(assignment: string, root?: string): { status: number | null; output: string } {
  const args = ["-I", "-X", "utf8", join(STARTER_KIT_DIR, "scripts", "check.py"), assignment];
  if (root !== undefined) {
    args.push(root);
  }
  const result = spawnSync(python ?? "python", args, { encoding: "utf8", env: { ...process.env, PYTHONDONTWRITEBYTECODE: "1" } });
  return { status: result.status, output: `${result.stdout}${result.stderr}` };
}

/** Copy the kit to a temporary folder, let `change` break it, and run the checker on the copy. */
function checkBroken(assignment: string, change: (root: string) => void): { status: number | null; output: string } {
  const root = mkdtempSync(join(tmpdir(), "kit-"));
  try {
    cpSync(STARTER_KIT_DIR, root, { recursive: true, filter: (source) => !/[\\/](\.venv|__pycache__|runs)$/u.test(source) });
    change(root);
    return check(assignment, root);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}

describe("the student kit", () => {
  it("has the three assignment folders, each with instructions, a rubric and a submission form", () => {
    for (const folder of FOLDERS) {
      for (const name of ["README.md", "RUBRIC.md", "SUBMIT.md"]) {
        assert.ok(existsSync(join(STARTER_KIT_DIR, folder, name)), `${folder}/${name} is missing`);
      }
    }
  });

  it("says, in every README, that the company is invented", () => {
    const readmes = kitFiles.filter(({ name }) => /(^|\/)README\.md$/u.test(name));
    assert.ok(readmes.length >= 5, "expected the kit's README, the world's and one per assignment");
    for (const { file, name } of readmes) {
      assert.match(readFileSync(file, "utf8"), /invented/iu, `${name} should say that the company is invented`);
    }
  });

  it("ships no key, no .env, no answers and nothing from the instructor's folder", () => {
    for (const { name } of kitFiles) {
      assert.doesNotMatch(name, /(^|\/)(solutions?|instructor)(\/|$)/iu, `${name} does not belong in the kit`);
      assert.ok(name === ".env.example" || !/(^|\/)\.env(\.|$)/u.test(name), `${name} must not ship`);
    }
    assert.ok(!readdirSync(STARTER_KIT_DIR).includes("quillon_bot"), "the package is for students to write in assignment 2");
    assert.match(text(".gitignore"), /^\.env$/mu);
  });

  it("keeps .env from Claude Code's file tools, and asks before anything that costs money", () => {
    const settings = JSON.parse(text(".claude/settings.json")) as { permissions: Record<string, string[]> };
    assert.ok(settings.permissions["deny"]?.includes("Read(./.env)"));
    const ask = settings.permissions["ask"] ?? [];
    for (const command of ["uv run python app.py *", "uv run python -m evals.run_golden *", "git push *"]) {
      assert.ok(ask.includes(`Bash(${command})`), `ask before ${command}`);
    }
  });

  it("gives each project skill a name and a description", () => {
    for (const skill of ["drift-check", "tutor"]) {
      const body = text(`.claude/skills/${skill}/SKILL.md`);
      assert.match(body, new RegExp(`^---\\nname: ${skill}\\ndescription: .{40,}`, "u"));
    }
  });

  it("names, in its README, scripts that exist", () => {
    const readme = text("README.md");
    for (const script of ["scripts/check.py", "scripts/smoke.py"]) {
      assert.ok(readme.includes(script), `README.md should mention ${script}`);
      assert.ok(existsSync(join(STARTER_KIT_DIR, script)), `${script} is missing`);
    }
  });

  it("sets up a private repository before the assignments that work on branches", () => {
    const readme = text("README.md");
    for (const step of ["git init", "gh auth login", "gh repo create", "--private"]) {
      assert.ok(readme.includes(step), `README.md should tell students to run ${step}`);
    }
    for (const folder of ["a2-seams-and-records", "a3-agent-built-golden-run"]) {
      assert.match(text(`${folder}/README.md`), /git switch -c \S+/u, `${folder} should start a branch`);
    }
  });

  it("retires assignment 1's tests when assignment 2 thins the app", () => {
    assert.match(text("a2-seams-and-records/README.md"), /delete `tests\/test_app\.py`/u);
  });
});

describe("the invented help centre", () => {
  const articles = kitFiles.filter(({ name }) => /^world\/help\/HC-\d{3}\.md$/u.test(name));
  const ids = new Set(articles.map(({ name }) => /HC-\d{3}/u.exec(name)?.[0]));

  it("has fifteen articles whose front matter names the right id", () => {
    assert.equal(articles.length, 15);
    for (const { file, name } of articles) {
      const body = lf(readFileSync(file, "utf8"));
      const id = /HC-\d{3}/u.exec(name)?.[0];
      assert.match(body, new RegExp(`^---\\nid: ${id}\\ntitle: .+\\nmodels: .+\\nupdated: \\d{4}-\\d{2}-\\d{2}\\n---\\n`, "u"), name);
    }
  });

  it("has golden questions that are well formed and cite articles that exist", () => {
    const lines = text("world/golden-questions.jsonl").split("\n").filter((line) => line.trim() !== "");
    const categories = new Set(["fact", "clarify", "multi-hop", "safety", "policy", "out-of-scope", "unanswerable"]);
    const seen = new Set<string>();
    assert.equal(lines.length, 17);
    for (const line of lines) {
      const golden = JSON.parse(line) as Record<string, unknown>;
      const id = String(golden["id"]);
      assert.match(id, /^g\d{2}$/u);
      assert.ok(!seen.has(id), `${id} is used twice`);
      seen.add(id);
      assert.ok(typeof golden["question"] === "string" && golden["question"].length > 10, id);
      assert.ok(categories.has(String(golden["category"])), `${id}: unknown category`);
      for (const field of ["must_mention", "must_not_mention", "sources"]) {
        assert.ok(Array.isArray(golden[field]), `${id}: ${field} should be a list`);
      }
      for (const source of golden["sources"] as string[]) {
        assert.ok(ids.has(source), `${id} cites ${source}, which is not in world/help`);
      }
    }
  });
});

describe("the kit's checker", { skip: needsPython }, () => {
  for (const assignment of ["a1", "a2", "a3"]) {
    it(`${assignment}: an untouched kit has work to finish and no failure`, () => {
      const { status, output } = check(assignment);
      assert.equal(status, 0, output);
      assert.match(output, /Summary: 0 failed, \d+ to finish, \d+ passed/u);
    });
  }

  it("asks for as many core tests as the assignment 2 rubric", () => {
    assert.match(text("a2-seams-and-records/RUBRIC.md"), /At least eight tests/u);
    const { output } = checkBroken("a2", (root) => {
      mkdirSync(join(root, "quillon_bot"), { recursive: true });
      for (const name of ["core.py", "messages.py", "retrieval.py", "records.py"]) {
        writeFileSync(join(root, "quillon_bot", name), "");
      }
      const tests = Array.from({ length: 7 }, (_, i) => `def test_${i}():\n    pass\n`).join("\n");
      writeFileSync(join(root, "tests", "test_core.py"), tests);
    });
    assert.match(output, /test_core\.py has 7 tests: write at least eight/u);
  });

  it("fails a sampling parameter that SDK 2 removed", () => {
    const { status, output } = checkBroken("a1", (root) => {
      const app = join(root, "app.py");
      writeFileSync(app, `${readFileSync(app, "utf8")}\nclient.messages.create(model=MODEL, max_tokens=10, temperature=0.7, messages=[])\n`);
    });
    assert.equal(status, 1, output);
    assert.match(output, /app\.py:\d+ passes temperature=/u);
  });

  it("fails a Gradio 5 history type", () => {
    const { status, output } = checkBroken("a1", (root) => {
      const app = join(root, "app.py");
      writeFileSync(app, readFileSync(app, "utf8").replace('api_name="chat"', 'api_name="chat", type="messages"'));
    });
    assert.equal(status, 1, output);
    assert.match(output, /passes type="messages", which Gradio 6 removed/u);
  });

  it("fails something that looks like an API key outside .env", () => {
    const { status, output } = checkBroken("a1", (root) => {
      // Built at run time, so that this file never holds anything that looks like a key.
      writeFileSync(join(root, "notes.md"), `my key: ${["sk", "ant", "api03", "x".repeat(24)].join("-")}\n`);
    });
    assert.equal(status, 1, output);
    assert.match(output, /looks like an API key is in notes\.md/u);
  });

  it("fails a .gitignore that no longer lists .env", () => {
    const { status, output } = checkBroken("a2", (root) => {
      const ignore = join(root, ".gitignore");
      writeFileSync(ignore, readFileSync(ignore, "utf8").replace(/^\.env$/mu, ""));
    });
    assert.equal(status, 1, output);
    assert.match(output, /\.gitignore must list \.env/u);
  });

  it("fails a span kept current across a yield", () => {
    const { status, output } = checkBroken("a3", (root) => {
      writeFileSync(
        join(root, "app.py"),
        [
          "def respond(message, history):",
          '    with tracer.start_as_current_span("turn"):',
          "        for text in stream():",
          "            yield text",
          "",
        ].join("\n"),
      );
    });
    assert.equal(status, 1, output);
    assert.match(output, /app\.py:2 keeps a span current across a yield/u);
  });

  it("fails a tracer provider made global", () => {
    const { status, output } = checkBroken("a3", (root) => {
      mkdirSync(join(root, "quillon_bot"), { recursive: true });
      writeFileSync(join(root, "quillon_bot", "tracing.py"), 'from phoenix.otel import register\nprovider = register(project_name="x")\n');
    });
    assert.equal(status, 1, output);
    assert.match(output, /without set_global_tracer_provider=False/u);
  });

  it("compiles every Python file in the kit", () => {
    const files = kitFiles.filter(({ name }) => name.endsWith(".py")).map(({ file }) => file);
    assert.ok(files.length >= 4);
    const result = spawnSync(python ?? "python", ["-I", "-c", "import sys, ast\nfor f in sys.argv[1:]: ast.parse(open(f, encoding='utf-8').read(), f)", ...files], {
      encoding: "utf8",
    });
    assert.equal(result.status, 0, result.stderr);
  });
});
