[![gh:crossjam/agentic-project-cookiecutter][python-package-cookiecutter-badge]][python-package-cookiecutter]
[![releases][release-badge]][releases] 
[![test-status][test-status-badge]][testing-workflow]

# (Python Package + Agentic Coding) Cookiecutter Template

_Forked from https://github.com/JnyJny/python-package-cookiecutter_

There are many [cookiecutter][cookiecutter] [templates][templates],
but this one is mine and I'm sharing it with you. Create complete Python 
packages with zero configuration - including CLI, testing, documentation, 
and automated PyPI publishing via GitHub Actions. 

**crossjam supplemental commentary**

This cookiecutter template has been, and is continually, extended to
incorporate support for agentic coding. A stock AGENTS.md and
CLAUDE.md are added to the generated as a start. There’s a nod towards
structure that I’ve found useful, e.g. a plans directory. Further
features, like selecting AI package dependencies, forthcoming. 

The goal is to generate a cut, connect to one of the more popular
agentic coding CLIs (Claude Code, Codex, Gemini CLI), and start
generating code.


## Features

- **Zero Configuration CI/CD** - Complete GitHub Actions workflows for testing, 
  building, and publishing to PyPI
- **CLI Ready** - [Typer](https://typer.tiangolo.com) CLI with help and autocompletion
- **Fast Dependencies** - [uv](https://docs.astral.sh/uv/) for lightning-fast package management
- **Quality Tools** - Pre-configured ruff, ty, pytest, and coverage reporting
- **Documentation** - [MkDocs](https://www.mkdocs.org/) with auto-deployment to GitHub Pages
- **Flexible** - Optional Pydantic settings, uv builds, cross-platform testing

Generated repositories include shared agent guidance for Codex, Claude Code,
Pi, OpenCode and Copilot. They include roborev review guidelines and tasks.
Generation is local by default. Opt in with `create_github_repo=true` to create
and push a repository, and set `make_github_repo_private=true` for private visibility.
Choose `initialize_roborev` to install local Git hooks and start the daemon.
The template and generated packages require Python 3.13 or later.
Use uv with `uv audit` support (tested with 0.13.5).

## Quick Start

### Create Your Project

From this checkout, run `uv run poe new` for six questions. Supply the
project name to skip the first one.

```console
uv run poe new "Lumen Gallery"
```

Projects are created next to this checkout by default. Use `-o ~/projects`
to choose another parent directory. See the [quick start](docs/quickstart.md)
for profiles and saved preferences. For all settings, run `uv run cookiecutter .`
or `uvx cookiecutter gh:crossjam/agentic-project-cookiecutter`.

### Start Developing

```console
cd ../lumen_gallery
uv run poe --help
uv run --locked poe qc        # Lint, formatting check, types and tests
uv run --locked poe security  # Source scan and online dependency audit
uv run --locked pip-audit --local --skip-editable  # Audit installed packages
uv run --locked poe ci        # Checks, coverage, audit and distribution build
```

## Documentation

See the [quick start](docs/quickstart.md), [template guide](docs/template-guide.md)
and [customization guide](docs/customization.md).

## Contributing

If you use direnv, review `.envrc` and run `direnv allow` in this checkout.
It syncs all locked dependency groups and activates `.venv`. Put personal
overrides in `.envrc.local`, a Git-ignored shell script loaded automatically
after activation. You can also use `uv run` without direnv.

**Warning!!** This repo is mainly a personal project and auditionware
for potential employers. Issues and PRs appreciated but may receive
slow or untimely consideration. Feel free to fork and forge on!

Found a bug or want to contribute? Please see the [Contributing
Guidelines](CONTRIBUTING.md) and feel free to open an issue or pull
request. 

## License

This template is released under the Apache License 2.0. Generated projects use the license you choose during template creation.

<!-- Links -->
[python-package-cookiecutter-badge]: https://img.shields.io/badge/Made_With_Cookiecutter-python--package--cookiecutter-green?style=for-the-badge
[python-package-cookiecutter]: https://github.com/crossjam/agentic-project-cookiecutter
[release-badge]: https://img.shields.io/github/v/release/crossjam/agentic-project-cookiecutter?sort=semver&display_name=tag&style=for-the-badge&color=green
[releases]: https://github.com/crossjam/agentic-project-cookiecutter/releases
[test-status-badge]: https://img.shields.io/github/actions/workflow/status/crossjam/agentic-project-cookiecutter/release.yaml?style=for-the-badge&label=Tests
[testing-workflow]: https://github.com/crossjam/agentic-project-cookiecutter/actions/workflows/release.yaml
[cookiecutter]: https://cookiecutter.readthedocs.io/en/stable/index.html
[templates]: https://www.cookiecutter.io/templates
