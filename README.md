# OpenWikidataEditor

[![CI](https://github.com/gbelbe/OpenWikidataEditor/actions/workflows/ci.yml/badge.svg)](https://github.com/gbelbe/OpenWikidataEditor/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/gbelbe/OpenWikidataEditor/graph/badge.svg)](https://codecov.io/gh/gbelbe/OpenWikidataEditor)
[![PyPI](https://img.shields.io/pypi/v/openwikidataeditor)](https://pypi.org/project/openwikidataeditor/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

```
  v0.1.0
```

**OpenWikidataEditor** is an open-source toolkit for querying and editing [Wikidata](https://www.wikidata.org/).

---

## Installation

```bash
pip install openwikidataeditor
```

### From source

```bash
git clone https://github.com/gbelbe/OpenWikidataEditor.git
cd OpenWikidataEditor
pip install -e ".[dev]"
```

---

## Development

```bash
pip install -e ".[dev]"

uv run ruff check .           # lint
uv run ruff format --check .  # format
uv run mypy src/              # types
uv run bandit -r src/ -c pyproject.toml  # security
uv run pytest --cov=src/openwikidataeditor  # tests + coverage
```

Install pre-commit hooks:

```bash
pip install pre-commit
pre-commit install
```

---

## CI / CD

Every push and pull request runs four parallel jobs via GitHub Actions:

| Job | Tool | What it checks |
|---|---|---|
| **Lint** | [ruff](https://docs.astral.sh/ruff/) | Code style, import order, common bugs |
| **Type check** | [mypy](https://mypy.readthedocs.io/) | Static type correctness |
| **Security** | [bandit](https://bandit.readthedocs.io/) + [pip-audit](https://pypi.org/project/pip-audit/) | SAST + known CVEs in dependencies |
| **Tests** | [pytest](https://pytest.org/) × Python 3.11 / 3.12 / 3.13 | Full test suite + coverage |

Coverage is uploaded to [Codecov](https://codecov.io/gh/gbelbe/OpenWikidataEditor) on every run.
Successful pushes to `master` are auto-published to PyPI via OIDC trusted publishing.

---

## License

MIT
