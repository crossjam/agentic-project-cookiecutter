# Working on the Python project template

This repository generates Python 3.13+ packages with Cookiecutter. Use uv for
dependency management and `uv_build` for generated distributions.

## Where to make changes

- Edit `new_project.py` for the six-question wizard.
- Edit `cookiecutter.json` for prompts and defaults, and `hooks/` for setup.
  CLI overrides can be strings. Test both Boolean `false` and the string
  `"false"` when changing flags that enable external actions.
- Edit `{{ cookiecutter.package_name }}/` for generated code, documentation,
  agent guidance and workflows. That directory's `AGENTS.md` describes the
  rendered project. Run its commands only after generation.
- Use the root `pyproject.toml` and `uv.lock` for template development.
  Put dependencies needed by generated projects in the template's own
  `pyproject.toml`. Each generated repository gets its own lockfile.
- Add regression tests under `tests/`. Check rendered output with a custom
  package name and exercise both sides of any option you change.

## Verification

Run `uv sync --locked` from the repository root. Use `uv run poe --help` to
list the tasks available in the current directory.

| From the repository root | Purpose |
| --- | --- |
| `uv run poe new` | Create a sibling project interactively |
| `uv run poe test_fast` | Run the fast suite used by template CI |
| `uv run poe test` | Run the full suite, including configuration and integration tests |
| `uv run ruff check --no-fix tests` | Lint template tests without editing them |
| `uv run poe ruff` | Apply lint fixes and formatting, then inspect the diff |
| `uv run --locked --group docs pip-audit --local --skip-editable` | Audit development and docs dependencies as in CI |

For a smoke test, `uv run poe bake` generates `tmp/thing/` and can overwrite
existing files there. Check the destination first. Keep GitHub creation and
roborev initialization off for routine generation. Avoid the root `clean` task.
It removes all of `tmp/` and attempts to delete the GitHub repository `thing`.

From the generated directory, run `uv run --locked poe qc` for lint, formatting
checks, types and tests. Run `uv run --locked poe security` for source and
dependency scans, and `uv run --locked poe build` for the wheel and source
distribution. Report any failed or skipped checks.

## Review and releases

When a roborev review is requested, use `roborev review --dirty --wait` for
uncommitted edits or `roborev review --branch --wait` for committed changes.
Check findings against the rendered project and rerun affected tests.

The root release workflow tests the template and creates GitHub releases.
Generated repositories have separate CI, security, PyPI and documentation
workflows. Run release, publishing or deployment tasks only when requested.
