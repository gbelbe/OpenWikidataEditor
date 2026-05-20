# OpenWikidataEditor — Claude Code guidelines

## Code quality gate (mandatory before every commit)

```bash
uv run ruff check .           # lint — must be clean
uv run ruff format --check .  # format — must be clean
uv run mypy src/openwikidataeditor/  # types — must be clean
uv run pytest tests/ -q       # tests — all must pass
```

Run `uv run ruff check --fix . && uv run ruff format .` to auto-fix most lint/format issues.

## Ruff rules to follow in new code

| Rule | Pattern to avoid | Correct pattern |
|------|-----------------|-----------------|
| I001 | Unsorted imports | stdlib → third-party → local, blank lines between groups |
| F401 | Unused import | Remove it entirely |
| UP037 | `"quoted"` type annotation | Unquoted (file must have `from __future__ import annotations`) |
| SIM103 | `if cond: return False; return True` | `return not cond` |
| B905 | `zip(a, b)` without `strict=` | `zip(a, b, strict=False)` |

## Mypy rules to follow in new code

- `str | None` passed where `str` expected → add `assert x is not None` before the call
- Every new `.py` file must start with `from __future__ import annotations`

## TDD + BDD workflow (mandatory)

This project follows strict TDD with BDD for behaviour specification.

**Before writing any implementation code for a new feature, you MUST:**

1. Write the Gherkin `.feature` file under `tests/features/`
2. List every unit test case — happy path, edge cases, error paths
3. Show which files will receive them and the function names
4. Wait for explicit user confirmation

**Only after approval:**
- Write the `pytest-bdd` step definitions under `tests/step_defs/`
- Write the unit tests under `tests/unit/`
- Write the implementation

## BDD conventions

- Feature files live in `tests/features/<domain>/` (e.g. `wikidata/`, `editor/`)
- Step definitions live in `tests/step_defs/test_<domain>.py`
- Unit tests live in `tests/unit/test_<module>.py`
- One `.feature` file per feature domain
- Scenario names must be human-readable business descriptions
- Shared `@given` / `@then` steps go in `tests/step_defs/conftest.py`

## Feature development workflow (mandatory)

Before writing any implementation code for a new feature, you MUST:

1. List every test case — happy path, edge cases, error paths
2. Show which test files will receive them and the function names
3. Wait for explicit user confirmation before writing any code

## Project conventions

- All HTTP calls to Wikidata go through `src/openwikidataeditor/client.py` — no raw httpx calls in logic files
- Use `src` layout — package lives in `src/openwikidataeditor/`
- CLI entry point: `owe` command via Typer
- Version bumping: `python scripts/bump_version.py X.Y.Z`
