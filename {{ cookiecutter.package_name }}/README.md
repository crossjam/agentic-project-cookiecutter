{%- if cookiecutter.readme_badges|string|lower == 'true' %}
[![Release][badge-release]][release]
![Version][badge-pypi-version]
![Release Date][badge-release-date]
![Python Version][badge-python-version]
![License][badge-license]
![Monthly Downloads][badge-monthly-downloads]
{% endif -%}
# {{ cookiecutter.package_name }} - {{ cookiecutter.project_name }}

> {{ cookiecutter.project_short_description }}

<!-- project description -->

## Features

<!-- project features --> 

## Installation

### pip

```console
python3 -m pip install {{ cookiecutter.package_name }}
```

### uvx
```console
uvx --from {{ cookiecutter.package_name }} {{ cookiecutter.cli_name }}
```

### uv

```console
uvx pip install {{ cookiecutter.package_name }}
```

## Usage

```console
{{ cookiecutter.cli_name }} --help
```


## Development

If you use direnv, review `.envrc` and run `direnv allow` in this checkout.
It syncs all locked dependency groups and activates `.venv`. Put personal
overrides in `.envrc.local`, a Git-ignored shell script loaded automatically
after activation. You can also use `uv run` without direnv.

Use Python {{ cookiecutter.python_version_min }} or later and [uv][uv] with
`uv audit` support (tested with uv 0.13.5). No global Poe installation or
virtual environment activation is needed.

```console
git clone {{ cookiecutter.repository }}
cd {{ cookiecutter.package_name }}
uv sync --locked
uv run poe --help
uv run --locked pip-audit --local --skip-editable  # Audit installed packages
```

[Project instructions](AGENTS.md) apply to humans and coding agents.
Use `uv run --locked poe <task>` to run [Poe the Poet][poe] tasks.

| Task | Purpose |
| --- | --- |
| `lint`, `format-check`, `typecheck` | Check individual rules without editing files |
| `check`, `qc` | Run all three checks, plus pytest for `qc` |
| `format`, `fix` | Format files or apply safe lint fixes and format |
| `test`, `test-fast`, `coverage` | Run pytest, skip slow tests, or produce terminal, HTML and XML reports |
| `security-code`, `audit` | Scan Python source or audit locked dependencies including development and docs groups |
| `security` | Run both security checks. The dependency audit needs network access |
| `build`, `ci` | Build distributions or run checks, coverage, online audit and build |

### Optional AI review

Install [roborev](https://www.roborev.io/docs/quickstart/) and configure your
preferred agent locally. Run `uv run poe review-init` once per clone to install
Git hooks and start the daemon, unless enabled during generation.
[Review criteria](REVIEW.md) are shared. Credentials and model selection stay local.

Use `uv run poe review` for uncommitted edits, `review-head` for the last commit,
`review-branch` for a branch, or `review-security` for a security review of
uncommitted changes. Reviews wait for a result and can consume model usage.
Check the daemon with `uv run poe review-status`. Normal checks and CI work without roborev.

### Release Management

This project uses automated release management with GitHub Actions:

#### Version Bumping
- `uv run poe publish_patch` - Bump patch version, commit, tag, and push
- `uv run poe publish_minor` - Bump minor version, commit, tag, and push
- `uv run poe publish_major` - Bump major version, commit, tag, and push

#### Release Notes
- `uv run poe changelog` - Generate changelog since last tag
- `uv run poe release-notes` - Generate release notes file

#### Automatic Releases
When you push a version tag (e.g., `v1.0.0`), the unified GitHub Actions workflow will:
1. **Test** - Run tests across all supported Python versions and OS combinations
2. **Publish** - Build and publish to PyPI (only if tests pass)
3. **GitHub Release** - Create GitHub release with auto-generated notes and artifacts (after the build succeeds)

This ensures a complete release pipeline where each step depends on the previous step's success.

#### MkDocs Documentation
- `uv run poe docs-serve` - Serve documentation locally
- `uv run poe docs-build` - Build documentation
- `uv run poe docs-deploy` - Deploy to GitHub Pages

The template includes MkDocs with {{ cookiecutter.mkdocs_theme }} theme and automatic deployment to GitHub Pages.

<hr>

[![gh:JnyJny/python-package-cookiecutter][python-package-cookiecutter-badge]][python-package-cookiecutter]

<!-- End Links -->

[python-package-cookiecutter-badge]: https://img.shields.io/badge/Made_With_Cookiecutter-python--package--cookiecutter-green?style=for-the-badge
[python-package-cookiecutter]: https://github.com/JnyJny/python-package-cookiecutter
{% if cookiecutter.readme_badges|string|lower == 'true' -%}
[badge-release]: {{ cookiecutter.repository }}/actions/workflows/release.yaml/badge.svg
[release]: {{ cookiecutter.repository }}/actions/workflows/release.yaml
[badge-pypi-version]: https://img.shields.io/pypi/v/{{ cookiecutter.package_name }}
[badge-release-date]: https://img.shields.io/github/release-date/{{ cookiecutter.github_username }}/{{ cookiecutter.package_name }}
[badge-python-version]: https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2F{{cookiecutter.github_username }}%2F{{ cookiecutter.package_name }}%2Fmain%2Fpyproject.toml
[badge-license]: https://img.shields.io/github/license/{{ cookiecutter.github_username }}/{{ cookiecutter.package_name }}
[badge-monthly-downloads]: https://img.shields.io/pypi/dm/{{ cookiecutter.package_name }}
{% endif -%}
[poe]: https://poethepoet.natn.io
[uv]: https://docs.astral.sh/uv/
[direnv]: https://direnv.net
