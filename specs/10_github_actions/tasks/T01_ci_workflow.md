# T01 — CI Workflow

## Purpose

Create a GitHub Actions workflow that automatically runs all 14 pytest-bdd tests on every push to `main` and on every pull request targeting `main`.

## Depends On

- `requirements.txt` — all dependencies (already exists)
- `tests/` — all pytest-bdd test files (already exists, 14 tests passing)

## File to Create

### `.github/workflows/ci.yml`

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    name: Run pytest-bdd tests
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python 3.11.9
        uses: actions/setup-python@v5
        with:
          python-version: "3.11.9"

      - name: Cache pip dependencies
        uses: actions/cache@v4
        with:
          path: ~/.cache/pip
          key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}
          restore-keys: |
            ${{ runner.os }}-pip-

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run tests
        env:
          ANTHROPIC_API_KEY: fake-key-for-ci
          JWT_SECRET: test-secret-for-ci
          JWT_ALGORITHM: HS256
          JWT_EXPIRE_MINUTES: "60"
        run: pytest tests/ -v
```

## Key Design Decisions

**Why `ANTHROPIC_API_KEY: fake-key-for-ci`?**
`src/chat/nodes.py` creates `llm = ChatAnthropic(...)` at module level. The SDK reads
`ANTHROPIC_API_KEY` at import time. All tests mock `llm`, so the fake key is never sent to
Anthropic — it only satisfies the import. Do NOT add the real key to GitHub Secrets for the test job.

**Why `ubuntu-latest`?**
Free tier, fast, matches Linux prod target. macOS runners cost 10× more minutes.

**Why `actions/cache@v4`?**
`requirements.txt` rarely changes. Caching `~/.cache/pip` cuts install time from ~60s to ~5s
on cache hits.

## Acceptance Criteria

- [ ] Workflow file exists at `.github/workflows/ci.yml`
- [ ] Workflow triggers on push to `main` AND on PRs to `main`
- [ ] All 14 tests pass in GitHub Actions (visible under repo → Actions tab)
- [ ] A failed test causes the workflow run to show as red (exit code ≠ 0)
- [ ] PR merge is blockable via GitHub branch protection rule requiring this check to pass

## No Agent Prompt Needed

This is a YAML config file, not generated Python code. Write the file directly — no pipeline run required.
