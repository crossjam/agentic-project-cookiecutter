"""tests the contents of the generated package."""

import ast
import re
import tomllib
from pathlib import Path

import pytest
import yaml
from cookiecutter.exceptions import FailedHookException
from cookiecutter.generate import generate_context
from cookiecutter.main import cookiecutter as bake
from cookiecutter.utils import create_env_with_context

from .conftest import check_project_contents


def test_default_project(
    generated_template_path: Path,
    cookiecutter_package_name: str,
    cookiecutter_extra_context: dict,
) -> None:
    """Tests the existence of content in the generated template."""
    assert check_project_contents(
        generated_template_path, cookiecutter_package_name, cookiecutter_extra_context
    )


def test_optional_direnv(template_root: Path, generated_template_path: Path) -> None:
    """Keep direnv opt-in and local overrides out of both repositories."""
    hook = (template_root / "hooks/post_gen_project.uv").read_text()
    assert "sh.direnv" not in hook
    config = (template_root / ".envrc").read_text()
    assert (generated_template_path / ".envrc").read_text() == config
    assert "watch_file pyproject.toml" in config
    assert "watch_file uv.lock" in config
    assert "uv sync --locked --all-groups" in config
    assert "source_env_if_exists .envrc.local" in config
    for root in (template_root, generated_template_path):
        assert ".envrc.local" in (root / ".gitignore").read_text().splitlines()


def test_agent_project(template_root: Path, tmp_path: Path) -> None:
    """A custom project must provide usable, consistent agent and CI entry points."""
    project = Path(
        bake(
            template=str(template_root),
            output_dir=tmp_path,
            no_input=True,
            accept_hooks=False,
            extra_context={
                "package_name": "widget_lib",
                "cli_name": "widgets",
                "full_name": "Alex Example",
                "github_username": "alex-example",
                "project_short_description": 'Group widgets by "color"',
                "use_pydantic_settings": "false",
                "log_to_file": "false",
            },
        )
    )
    source = project / "src" / "widget_lib"
    tree = ast.parse((source / "__main__.py").read_text())
    assert any(
        isinstance(node, ast.keyword)
        and node.arg == "help"
        and isinstance(node.value, ast.Constant)
        and node.value.value == 'Group widgets by "color"'
        for node in ast.walk(tree)
    )
    assert not (source / "settings.py").exists()
    assert "logger.add(" not in (source / "__main__.py").read_text()
    instructions = (project / "AGENTS.md").read_text()
    assert "src/widget_lib/" in instructions
    assert "uv run widgets --help" in instructions
    assert "copyedit_ai" not in instructions
    assert (project / "CLAUDE.md").read_text().strip() == "@AGENTS.md"
    assert "../AGENTS.md" in (project / ".github/copilot-instructions.md").read_text()
    config = tomllib.loads((project / ".roborev.toml").read_text())
    assert config["review_md_fallback"]
    assert (project / "REVIEW.md").is_file()
    assert "agent" not in config
    metadata = tomllib.loads((project / "pyproject.toml").read_text())
    assert metadata["project"]["authors"][0]["name"] == "Alex Example"
    assert metadata["project"]["description"] == 'Group widgets by "color"'
    assert metadata["project"]["requires-python"].startswith(">=3.13,")
    assert metadata["tool"]["widget_lib"]["ci"]["test-python-versions"][0] == "3.13"
    tasks = metadata["tool"]["poe"]["tasks"]
    workflows = project / ".github/workflows"
    for name in ("ci.yml", "security.yml", "release.yaml", "docs.yml"):
        text = (workflows / name).read_text()
        workflow = yaml.safe_load(text)
        if name in {"ci.yml", "security.yml"}:
            assert {"pull_request", "workflow_call"} <= workflow[
                True
            ].keys()  # PyYAML parses on as True
            assert workflow["permissions"] == {"contents": "read"}
        for command in re.findall(r"poe ([\w-]+)", text):
            assert command in tasks


def test_unsupported_python(template_root: Path, tmp_path: Path) -> None:
    """Reject overrides below the minimum before installing dependencies."""
    with pytest.raises(FailedHookException, match="Hook script failed"):
        bake(
            template=str(template_root),
            output_dir=tmp_path,
            no_input=True,
            extra_context={"python_version_min": "3.12", "create_github_repo": False},
        )


def test_cli_false_flags(template_root: Path) -> None:
    """String overrides from the CLI must never enable external side effects."""
    context = generate_context(context_file=str(template_root / "cookiecutter.json"))
    values = context["cookiecutter"]
    assert values["create_github_repo"] is False
    hook = (template_root / "hooks/post_gen_project.uv").read_text()
    env = create_env_with_context(context)
    for value in ("false", "False", False):
        values.update(create_github_repo=value, initialize_roborev=value)
        rendered = env.from_string(hook).render(**context)
        assert "sh.gh.repo.create" not in rendered
        assert "sh.roborev(" not in rendered
    values.update(create_github_repo="true", initialize_roborev=True)
    rendered = env.from_string(hook).render(**context)
    assert "sh.gh.repo.create" in rendered
    assert "sh.roborev(" in rendered
