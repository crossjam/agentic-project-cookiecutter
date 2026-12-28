# GitHub Actions Workflows for Template Repository

This directory contains GitHub Actions workflows for the cookiecutter template repository itself.

## Workflows

### release.yaml - Test and Release Template

A CI/CD pipeline for the cookiecutter template repository with the following stages:

1. **test** - Run template tests across multiple Python versions
2. **github-release** - Create GitHub releases with auto-generated changelogs

### Triggers

- **Pull Requests**: Runs tests on all PRs to main branch
- **Tags**: Creates GitHub releases for semantic version tags (v1.0.0, v1.2.3, etc.)
- **Manual**: Can be triggered manually via workflow_dispatch

### Testing

Each Python version installs the locked development and documentation
dependencies and runs `uv run --locked --group docs pip-audit --local --skip-editable`.
An audit failure blocks the test job and any dependent release.

The workflow runs the fast test suite (`poe test_fast`) across multiple Python versions to validate that the template generates correctly and all basic functionality works.

**Dynamic Python Version Detection**: The workflow extracts test versions from `pyproject.toml`:

```toml
[tool.agentic-project-cookiecutter.ci]
test-python-versions = ["3.13", "3.14", "3.15"]
```

The workflow reads this list as TOML and serializes it as JSON for the matrix.

### Release Process

When a semantic version tag is pushed (e.g., `v1.0.0`):

1. **Auto-changelog Generation**: Uses BobAnkh/auto-generate-changelog to update CHANGELOG.md
2. **Release Notes**: Generates commit-based release notes since the last tag
3. **GitHub Release**: Creates a GitHub release with the generated notes

### Usage

To create a release:

```bash
# Create and push a semantic version tag
git tag v1.0.0
git push origin v1.0.0
```

The workflow will automatically:
- Run tests to ensure template quality
- Update the CHANGELOG.md file
- Create a GitHub release with release notes
- Commit the changelog updates back to the repository

### No PyPI Publishing

This workflow is specifically designed for the cookiecutter template repository and does **not** publish to PyPI, since the template itself is not a Python package but rather a project generator.
