"""Check your work on an assignment, and guard against the mistakes coding agents make most often.

    python scripts/check.py a1        (or a2, a3)
    python scripts/check.py a1 PATH   (check a copy of the kit somewhere else)

Each line is PASS, TO FINISH (work not done yet) or FAIL (something is wrong). It exits with 1 if
anything failed. It uses only the standard library and never calls the API, so it is free to run,
and safe to give to Claude Code as a check (see CLAUDE.md).
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

PASS, TODO, FAIL = "PASS", "TO FINISH", "FAIL"
KEY_PATTERN = re.compile(r"sk-ant-[A-Za-z0-9_\-]{8,}")
RETIRED_MODEL = re.compile(r"\bclaude-(?:instant|2|3)(?:[-.]|\b)")
SAMPLING = {"temperature", "top_p", "top_k"}
TEXT_SUFFIXES = {".py", ".md", ".toml", ".json", ".jsonl", ".txt", ".cfg", ".ini", ".yml", ".yaml"}
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", "node_modules", "runs", ".gradio"}


class Report:
    def __init__(self, title: str) -> None:
        self.title = title
        self.lines: list[tuple[str, str]] = []

    def add(self, status: str, message: str) -> None:
        self.lines.append((status, message))

    def show(self) -> int:
        print(self.title)
        for status, message in self.lines:
            print(f"  {status:<10}  {message}")
        failed = sum(status == FAIL for status, _ in self.lines)
        todo = sum(status == TODO for status, _ in self.lines)
        passed = sum(status == PASS for status, _ in self.lines)
        print(f"\nSummary: {failed} failed, {todo} to finish, {passed} passed")
        return 1 if failed else 0


def files(root: Path, suffixes: set[str] = TEXT_SUFFIXES) -> Iterator[Path]:
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in suffixes and not SKIP_DIRS & set(path.relative_to(root).parts):
            yield path


def parse(path: Path) -> ast.Module | None:
    try:
        return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (SyntaxError, UnicodeDecodeError):
        return None


def function(tree: ast.Module | None, name: str) -> ast.FunctionDef | None:
    if tree is None:
        return None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    return None


def unfinished(node: ast.FunctionDef | None) -> bool:
    """True if the function is missing, or its body (after the docstring) only raises NotImplementedError."""
    if node is None:
        return True
    body = [stmt for stmt in node.body if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant))]
    return len(body) == 1 and isinstance(body[0], ast.Raise) and "NotImplementedError" in ast.unparse(body[0])


def string_value(tree: ast.Module | None, name: str) -> str:
    """The value of a module-level NAME = "string" (or f-string, as source text)."""
    if tree is None:
        return ""
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                return node.value.value
            return ast.unparse(node.value)
    return ""


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


# ---------------------------------------------------------------- guards, run for every assignment


def guards(root: Path, report: Report) -> None:
    gitignore = root / ".gitignore"
    ignored = gitignore.read_text(encoding="utf-8").splitlines() if gitignore.exists() else []
    if ".env" in (line.strip() for line in ignored):
        report.add(PASS, ".env is listed in .gitignore, so your key stays out of Git")
    else:
        report.add(FAIL, ".gitignore must list .env on a line of its own: your API key lives there")

    try:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", ".env"], cwd=root, capture_output=True, text=True)
    except OSError:  # Git is not installed: nothing can be tracked
        tracked = None
    if tracked is not None and tracked.returncode == 0:
        report.add(FAIL, ".env is tracked by Git: run  git rm --cached .env  and rotate the key in the Console")

    leaks = []
    for path in files(root):
        if path.name.startswith(".env"):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            if KEY_PATTERN.search(line):
                leaks.append(f"{rel(path, root)}:{number}")
    if leaks:
        report.add(FAIL, "something that looks like an API key is in " + ", ".join(leaks) + " (keys belong in .env only)")
    else:
        report.add(PASS, "no API key in any file outside .env")

    settings = root / ".claude" / "settings.json"
    try:
        deny = json.loads(settings.read_text(encoding="utf-8")).get("permissions", {}).get("deny", [])
    except (OSError, ValueError):
        deny = []
    if "Read(./.env)" in deny:
        report.add(PASS, ".claude/settings.json keeps .env from Claude Code's file tools and commands such as cat")
    else:
        report.add(FAIL, ".claude/settings.json must deny Read(./.env): put the deny rule back")

    drift = []
    for path in files(root, {".py"}):
        if rel(path, root) == "scripts/check.py":
            continue
        tree = parse(path)
        if tree is None:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                for keyword in node.keywords:
                    if keyword.arg in SAMPLING:
                        drift.append(f"{rel(path, root)}:{node.lineno} passes {keyword.arg}=, which SDK 2 removed and the API rejects")
                    if keyword.arg == "type" and isinstance(keyword.value, ast.Constant) and keyword.value.value in ("messages", "tuples"):
                        drift.append(f'{rel(path, root)}:{node.lineno} passes type="{keyword.value.value}", which Gradio 6 removed')
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and RETIRED_MODEL.search(node.value):
                drift.append(f"{rel(path, root)}:{node.lineno} names a retired model, {RETIRED_MODEL.search(node.value).group(0)}...")
    for problem in drift:
        report.add(FAIL, problem)
    if not drift:
        report.add(PASS, "no sampling parameters, no Gradio 5 history types, no retired model ids")


# ---------------------------------------------------------------- the assignments


def submission(root: Path, folder: str, report: Report) -> None:
    path = root / folder / "SUBMIT.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if text and "(write here)" not in text and "TODO" not in text:
        report.add(PASS, f"{folder}/SUBMIT.md is filled in")
    else:
        report.add(TODO, f"{folder}/SUBMIT.md still has sections to write")


def check_a1(root: Path, report: Report) -> None:
    app = root / "app.py"
    tree = parse(app) if app.exists() else None
    if tree is None:
        report.add(FAIL, "app.py is missing or does not parse")
        return
    source = app.read_text(encoding="utf-8")
    policy = string_value(tree, "POLICY")
    if "TODO" in policy or len(policy) < 400:
        report.add(TODO, "app.py: write the POLICY part of the system prompt from world/policies.md (step 2)")
    else:
        report.add(PASS, "app.py: the policy is written")
    for name, step in (("load_help_centre", 2), ("to_anthropic_messages", 3), ("respond", 4)):
        if unfinished(function(tree, name)):
            report.add(TODO, f"app.py: {name}() still raises NotImplementedError (step {step})")
        else:
            report.add(PASS, f"app.py: {name}() is written")
    respond = function(tree, "respond")
    if respond is not None and not unfinished(respond):
        body = ast.unparse(respond)
        if ".messages.stream(" not in body:
            report.add(TODO, "app.py: respond() should stream with client.messages.stream(...) (step 4)")
        if "max_tokens" not in body or "refusal" not in body:
            report.add(TODO, "app.py: respond() should say something when stop_reason is max_tokens or refusal (step 5)")
        if "except anthropic." not in body:
            report.add(TODO, "app.py: respond() should catch the SDK's errors and show a friendly message (step 5)")
    if 'environ.get("QUILLON_MODEL"' in source or 'getenv("QUILLON_MODEL"' in source:
        report.add(PASS, "app.py: the model comes from QUILLON_MODEL, so you can switch it without editing code")
    else:
        report.add(TODO, "app.py: read the model id from the QUILLON_MODEL environment variable")
    submission(root, "a1-get-it-talking", report)


def spans_across_yield(tree: ast.Module) -> list[int]:
    """Line numbers of `with ...start_as_current_span(...)` blocks that contain a yield."""
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.With) and "start_as_current_span" in ast.unparse(node.items[0].context_expr):
            if any(isinstance(inner, (ast.Yield, ast.YieldFrom)) for inner in ast.walk(node)):
                found.append(node.lineno)
    return found


def check_a2(root: Path, report: Report) -> None:
    package = root / "quillon_bot"
    missing = [name for name in ("core.py", "messages.py", "retrieval.py", "records.py") if not (package / name).exists()]
    if missing:
        report.add(TODO, "quillon_bot/ needs " + ", ".join(missing) + " (see a2-seams-and-records/README.md)")
        submission(root, "a2-seams-and-records", report)
        return
    report.add(PASS, "quillon_bot/ has core, messages, retrieval and records")
    core = (package / "core.py").read_text(encoding="utf-8")
    if re.search(r"\bAnthropic\(", core):
        report.add(FAIL, "quillon_bot/core.py makes its own client: pass the client in, so tests can pass a fake")
    if re.search(r"^\s*(import gradio|from gradio)", core, re.MULTILINE):
        report.add(FAIL, "quillon_bot/core.py imports gradio: the core must not know about the user interface")
    retrieval = parse(package / "retrieval.py")
    if retrieval is not None and any(isinstance(n, ast.ClassDef) and n.name == "Passage" for n in ast.walk(retrieval)):
        report.add(PASS, "quillon_bot/retrieval.py defines Passage, the type the seam returns")
    else:
        report.add(TODO, "quillon_bot/retrieval.py should define a Passage type (id, title, text, score)")
    records = (package / "records.py").read_text(encoding="utf-8")
    fields = ["conversation_id", "retrieved_ids", "stop_reason", "input_tokens", "output_tokens", "latency_ms"]
    absent = [name for name in fields if name not in records]
    if absent:
        report.add(TODO, "quillon_bot/records.py: the turn record still needs " + ", ".join(absent))
    else:
        report.add(PASS, "quillon_bot/records.py records what a trace and an eval will need")
    app = root / "app.py"
    if app.exists() and ".messages.stream(" in app.read_text(encoding="utf-8"):
        report.add(TODO, "app.py still calls the API itself: it should only build the UI and call the core")
    tests = root / "tests" / "test_core.py"
    test_count = len(re.findall(r"^def test_", tests.read_text(encoding="utf-8"), re.MULTILINE)) if tests.exists() else 0
    if test_count >= 8:
        report.add(PASS, f"tests/test_core.py has {test_count} tests")
        # -o addopts= drops the project's own -q, so -q here prints the "N passed" summary line.
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-o", "addopts=", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
        last = (result.stdout.strip().splitlines() or ["(no output)"])[-1]
        report.add(PASS if result.returncode == 0 else FAIL, f"pytest: {last}")
    else:
        report.add(TODO, f"tests/test_core.py has {test_count} tests: write at least eight, with a fake client")
    submission(root, "a2-seams-and-records", report)


def check_a3(root: Path, report: Report) -> None:
    runner = root / "evals" / "run_golden.py"
    report.add(PASS if runner.exists() else TODO, "evals/run_golden.py " + ("exists" if runner.exists() else "is not written yet"))
    tracing = root / "quillon_bot" / "tracing.py"
    if tracing.exists():
        text = tracing.read_text(encoding="utf-8")
        if "register(" in text and "set_global_tracer_provider=False" not in text:
            report.add(FAIL, "quillon_bot/tracing.py: register(...) without set_global_tracer_provider=False fills Phoenix with Gradio's HTTP spans")
        else:
            report.add(PASS, "quillon_bot/tracing.py keeps its tracer provider to itself")
    else:
        report.add(TODO, "quillon_bot/tracing.py is not written yet")
    for path in [root / "quillon_bot" / "core.py", root / "app.py"]:
        tree = parse(path) if path.exists() else None
        for line in spans_across_yield(tree) if tree else []:
            report.add(FAIL, f"{rel(path, root)}:{line} keeps a span current across a yield: Gradio streams each step in another thread")
    golden_ids = set()
    golden = root / "world" / "golden-questions.jsonl"
    if golden.exists():
        golden_ids = {json.loads(line)["id"] for line in golden.read_text(encoding="utf-8").splitlines() if line.strip()}
    complete = []
    for results in sorted((root / "runs").glob("*/results.jsonl")) if (root / "runs").exists() else []:
        ids = {json.loads(line).get("id") for line in results.read_text(encoding="utf-8").splitlines() if line.strip()}
        if golden_ids and golden_ids <= ids:
            complete.append(results.parent.name)
    if complete:
        report.add(PASS, f"a full golden run is in runs/{complete[-1]}/")
    else:
        report.add(TODO, "no run of all the golden questions in runs/ yet")
    review = root / "a3-agent-built-golden-run" / "PR-REVIEW.md"
    text = review.read_text(encoding="utf-8") if review.exists() else ""
    if re.search(r"https://github\.com/[^/\s]+/[^/\s]+/pull/\d+", text):
        report.add(PASS, "PR-REVIEW.md links your pull request")
    else:
        report.add(TODO, "PR-REVIEW.md should link your pull request")
    submission(root, "a3-agent-built-golden-run", report)


CHECKS = {"a1": ("Assignment 1: get it talking", check_a1), "a2": ("Assignment 2: seams and records", check_a2), "a3": ("Assignment 3: an agent-built golden run", check_a3)}


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in CHECKS:
        print(__doc__)
        return 2
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    title, check = CHECKS[argv[0]]
    report = Report(f"{title}  ({root})")
    guards(root, report)
    check(root, report)
    return report.show()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
