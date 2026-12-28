"""Test that poe tasks work correctly in generated projects."""

import subprocess
import tomllib
from pathlib import Path

import pytest


def test_poe_tasks_exist(generated_template_path: Path) -> None:
    """Test that all expected poe tasks are defined in generated project."""
    pyproject_path = generated_template_path / "pyproject.toml"
    assert pyproject_path.exists()

    tasks = tomllib.loads(pyproject_path.read_text())["tool"]["poe"]["tasks"]
    expected = {
        "lint",
        "format-check",
        "format",
        "fix",
        "typecheck",
        "check",
        "test",
        "test-fast",
        "coverage",
        "qc",
        "security-code",
        "audit",
        "security",
        "ci",
        "build",
        "docs-build",
        "docs-serve",
        "review-init",
        "review",
        "review-branch",
        "review-head",
        "review-security",
        "review-status",
        "ty",
        "ruff-check",
        "ruff-format",
        "ruff",
        "publish_patch",
        "publish_minor",
        "publish_major",
        "publish",
        "clean",
        "tree",
    }
    assert not expected.difference(tasks)


@pytest.mark.parametrize(
    ("task", "violation"),
    [("lint", "import os"), ("format-check", "value=  42"), ("qc", "import os")],
)
def test_validation_does_not_fix(
    generated_template_path: Path,
    task: str,
    violation: str,
) -> None:
    """A failed check must leave fixable violations for the user to inspect."""
    probe = generated_template_path / "src" / "validation_probe.py"
    probe.write_text(violation + "\n")
    try:
        result = subprocess.run(
            ["uv", "run", "--locked", "poe", task],  # noqa: S607
            cwd=generated_template_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode != 0
        assert probe.name in result.stdout + result.stderr
        assert probe.read_text() == violation + "\n"
    finally:
        probe.unlink(missing_ok=True)


def test_poe_tasks_execute(generated_template_path: Path) -> None:
    """Test that key poe tasks execute without errors in generated project."""
    # Tasks that should work without additional setup
    safe_tasks = ["tree", "clean"]

    for task in safe_tasks:
        result = subprocess.run(
            ["uv", "run", "poe", task],  # noqa: S607
            cwd=generated_template_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, f"Task '{task}' failed: {result.stderr}"


def test_poe_test_task(generated_template_path: Path) -> None:
    """Test that the poe test task works in generated project."""
    result = subprocess.run(
        ["uv", "run", "poe", "test"],  # noqa: S607
        cwd=generated_template_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, f"poe test failed: {result.stderr}"
    assert "passed" in result.stdout, "Tests should pass in generated project"


def test_poe_ruff_tasks(generated_template_path: Path) -> None:
    """Test that ruff tasks work in generated project."""
    for task in ["ruff-check", "ruff-format", "ruff"]:
        result = subprocess.run(
            ["uv", "run", "poe", task],  # noqa: S607
            cwd=generated_template_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, f"Task '{task}' failed: {result.stderr}"


def test_poe_type_checking_tasks(generated_template_path: Path) -> None:
    """Test that type checking tasks work in generated project."""
    for task in ["ty"]:
        result = subprocess.run(
            ["uv", "run", "poe", task],  # noqa: S607
            cwd=generated_template_path,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, f"Task '{task}' failed: {result.stderr}"


def test_poe_check_task(generated_template_path: Path) -> None:
    """Test that the comprehensive check task works."""
    result = subprocess.run(
        ["uv", "run", "poe", "check"],  # noqa: S607
        cwd=generated_template_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, f"poe check failed: {result.stderr}"


@pytest.mark.slow
def test_poe_qc_task(generated_template_path: Path) -> None:
    """Test that the quality control task works (marked as slow)."""
    result = subprocess.run(
        ["uv", "run", "poe", "qc"],  # noqa: S607
        cwd=generated_template_path,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,  # 2 minutes timeout
    )
    assert result.returncode == 0, f"poe qc failed: {result.stderr}"
