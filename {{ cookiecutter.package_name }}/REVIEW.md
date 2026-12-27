# Reviewing {{ cookiecutter.project_name }}

Prioritize concrete defects in changed code. Check for incorrect behavior, unsafe
input handling, disclosure of secrets, missing error paths and regressions in
the public Python API or `{{ cookiecutter.cli_name }}` CLI.

- Check compatibility with Python {{ cookiecutter.python_version_min }} and the configured test matrix.
- Look for tests covering changed behavior and failure cases.
- Check that dependency changes include the corresponding uv.lock update.
- Flag unnecessary complexity only when it creates a specific maintenance risk.

For each finding, cite the location, describe a reproducible failure or risk and
suggest a focused correction. Separate confirmed defects from questions.
Leave routine formatting and lint feedback to Ruff.
