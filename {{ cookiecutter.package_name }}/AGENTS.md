# {{ cookiecutter.project_name }}

{{ cookiecutter.project_short_description }}

## Working in this repository

- Python {{ cookiecutter.python_version_min }} to below {{ cookiecutter.python_version_max }}. Develop with Python {{ cookiecutter.python_version_dev }}.
- Application code lives in `src/{{ cookiecutter.package_name }}/`. Run the Typer CLI with `uv run {{ cookiecutter.cli_name }} --help`.
- Keep tests in `tests/` and update `docs/` for user-visible changes.
- Run `uv sync --locked` on a fresh clone. Use `uv add` or `uv add --dev` for dependencies and commit the resulting `uv.lock`.

## Verification

Use `uv run --locked poe <task>`. Run `uv run poe --help` for the full list.

| Task | When to use it |
| --- | --- |
| `check` | Check lint, formatting and types without editing files |
| `fix` | Apply safe Ruff fixes and format files, then inspect the diff |
| `test` | Run pytest, optionally passing a test path or -k expression |
| `qc` | Run checks and tests before handing off changes |
| `security` | Scan source and audit locked dependencies online |
| `ci` | Run checks, coverage, online audit and package build |

Keep edits focused, add regression tests for bugs and report any checks skipped or failing.
Use `REVIEW.md` for review criteria. When requested, run `uv run poe review` for
uncommitted changes or `uv run poe review-branch` for committed branch changes.
Review findings before applying fixes and rerun affected checks.

Only tag, push or publish releases at the user's explicit request.
