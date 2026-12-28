# Quick Start Guide

Get your Python package up and running in minutes with this cookiecutter template.

## Prerequisites

### Required Tools

| Tool | Required | Purpose |
|------|----------|---------|
| [git](https://git-scm.com/downloads) | ✅ | Version control system |
| [uv](https://docs.astral.sh/uv/) | ✅ | Python and dependency management |

### Optional Tools

| Tool | Purpose |
|------|---------|
| [direnv](https://direnv.net) | Automatic virtual environment activation |
| [gh](https://github.com/cli/cli) | GitHub CLI for repository creation |

### Accounts (Optional but Recommended)
- **GitHub account** for repository hosting and CI/CD
- **PyPI account** for package publishing

## Step 1: Create Your Project

From this checkout, run `uv run poe new`. uv installs Cookiecutter for you.

1. Enter a name like **Lumen Gallery**. The package becomes `lumen_gallery`
   and the command becomes `lumen-gallery`.
2. Write a short description.
3. Choose Apache 2.0 (default), MIT, BSD 3-Clause, GNU GPLv3 or MPL 2.0.
4. Choose local (default), private GitHub or public GitHub.
5. Choose **standard** for Pydantic settings and file logging,
   **lightweight** for settings alone or **minimal** for neither.
6. Choose whether to initialize roborev hooks and start the daemon (default off).

To skip the name prompt and set the parent directory, run
`uv run poe new "Lumen Gallery" -o ~/projects`. Without `-o`, the project
is created next to the template checkout.

Git supplies the author name and email. The wizard reads the GitHub login
using `gh api user --jq .login`. Before creating a remote it checks that
the handle matches the authenticated account. Run `gh auth login` if needed.
Local projects can proceed with a warning when GitHub is unavailable.
Review placeholder links before publishing.

Save preferences in `~/.cookiecutterrc` to reuse them across projects.

```yaml
default_context:
  full_name: Alex Example
  email: alex@example.org
  license: MIT
  cli_profile: lightweight
  initialize_roborev: false
```

The wizard always defaults to local creation. For a custom CLI name, Python
versions, testing matrix, documentation theme or no license, use the full
questionnaire with `uv run cookiecutter .`. Without a checkout, run
`uvx cookiecutter gh:crossjam/agentic-project-cookiecutter`.

## Step 2: Navigate to Your Project

```console
cd ../lumen_gallery
```

Your project is now created with:
- ✅ Virtual environment created
- ✅ Dependencies installed
- ✅ Git repository initialized
- ✅ Initial commit made
- ✅ (Optional) GitHub repository created

## Step 3: Explore Your Project

### View Available Tasks
```console
poe --help
```

You'll see tasks for:
- **Testing**: `poe test`, `poe coverage`
- **Code Quality**: `uv run poe check`, `uv run poe qc`, `uv run poe security`
- **Publishing**: `poe publish_patch`, `poe publish_minor`, `poe publish_major`
- **Documentation**: `poe docs-serve`, `poe docs-build`, `poe docs-deploy`
- **Utilities**: `poe clean`, `poe tree`

### Run Your CLI
```console
# Via python module
python -m your_package_name --help

# Or if installed in development mode
your_package_name --help
```

### Run Quality Checks
```console
poe qc
```

This runs:
- Type checking with `ty`
- Linting and formatting with `ruff`
- Tests with `pytest`
- Coverage reporting

## Step 4: Start Developing

### Edit Your Code
Your main code lives in:
- `src/your_package_name/__main__.py` - CLI entry point
- `src/your_package_name/__init__.py` - Package initialization
- `src/your_package_name/self_subcommand.py` - Built-in commands
- `src/your_package_name/settings.py` - Configuration (if enabled)

### Add Tests
Write tests in the `tests/` directory:
- `tests/test_cli.py` - CLI testing examples provided

### Update Documentation
- Edit `README.md` for your project description
- Add documentation in `docs/` directory
- Documentation auto-deploys to GitHub Pages

## Step 5: Publish Your Package

### Test Publishing (Optional)
```console
# Build your package
uv build

# Check the built package
ls dist/
```

### Publish to PyPI
```console
# For bug fixes
poe publish_patch

# For new features  
poe publish_minor

# For breaking changes
poe publish_major
```

This will:
1. ✅ Run all quality checks
2. ✅ Version your package
3. ✅ Create a git tag
4. ✅ Trigger GitHub Actions
5. ✅ Build and publish to PyPI
6. ✅ Create GitHub release
7. ✅ Deploy documentation

## Common Development Workflow

```console
# Make changes to your code
vim src/your_package_name/__main__.py

# Run quality checks
poe qc

# Run tests
poe test

# Commit your changes
git add .
git commit -m "Add new feature"

# When ready to release
poe publish_patch
```

## Next Steps

- **[Template User Guide](template-guide.md)** - Detailed feature documentation
- **[Customization Guide](customization.md)** - Modify your project
- **GitHub Workflows** - See template-guide.md for CI/CD pipeline details

## Troubleshooting

### Common Issues

**Virtual environment not activated?**
```console
source .venv/bin/activate  # Manual activation
# If you use direnv, review .envrc and any .envrc.local before enabling it
direnv allow
```

**Tests failing?**
```console
poe test -v  # Verbose test output
```

**Build failing?**
```console
uv build --verbose  # Detailed build output
```

**GitHub Actions failing?**
- Check the Actions tab in your GitHub repository
- Ensure PyPI trusted publishing is configured (see template-guide.md)

### Getting Help

- **GitHub Issues**: Report bugs or ask questions
- **Documentation**: Check the complete template guide
- **Community**: Join discussions on GitHub