# Feature 10 — GitHub Actions CI

## Goal

Run all 14 pytest-bdd tests automatically on every push to `main` and on every pull request.

This ensures no regression is ever merged without tests passing.

---

## Why no pipeline runner?

GitHub Actions workflows are YAML configuration files, not Python code. The LangGraph pipeline is designed for generating Python/JavaScript source code. For CI config, we write the YAML directly — it is simpler, reviewable, and has no moving parts.

---

## What runs in CI

1. **Checkout** — clone the repo
2. **Set up Python 3.11.9** — matches local `ai-shared` pyenv environment
3. **Cache pip** — speeds up subsequent runs (cache key = `requirements.txt` hash)
4. **Install dependencies** — `pip install -r requirements.txt`
5. **Run tests** — `pytest tests/ -v` (all 14 BDD tests)

---

## Environment variables in CI

The tests mock all LLM calls, so no real Anthropic API key is used. However, `ChatAnthropic` is instantiated at module load time in `src/chat/nodes.py`, which will fail if `ANTHROPIC_API_KEY` is completely absent. The workflow sets a dummy value to satisfy the SDK import.

| Variable | CI value | Why |
|---|---|---|
| `ANTHROPIC_API_KEY` | `fake-key-for-ci` | Satisfies module-level SDK init; never used (LLM is mocked) |
| `JWT_SECRET` | `test-secret-for-ci` | Required by auth module at import |
| `JWT_ALGORITHM` | `HS256` | Matches default |
| `JWT_EXPIRE_MINUTES` | `60` | Required by auth module |

---

## Tasks

| Task | File | Output |
|---|---|---|
| T01 | `tasks/T01_ci_workflow.md` | `.github/workflows/ci.yml` |

---

## Trigger strategy

| Event | Branches | Why |
|---|---|---|
| `push` | `main` | Catch regressions the moment they land |
| `pull_request` | `main` | Gate merges — PR shows green/red before merge |
