"""tests the contents of the generated package."""

import re
import tomllib
from pathlib import Path

import pytest
import yaml
from cookiecutter.exceptions import FailedHookException
from cookiecutter.main import cookiecutter as bake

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


def test_agent_project(template_root: Path, tmp_path: Path) -> None:
    """A custom project must provide usable, consistent agent and CI entry points."""
    project = Path(
        bake(
            template=str(template_root),
            output_dir=tmp_path,
            no_input=True,
            accept_hooks=False,
            extra_context={"package_name": "widget_lib", "cli_name": "widgets"},
        )
    )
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
