"""Exercise the short wizard and GitHub identity checks without publishing."""

import os
import subprocess
from pathlib import Path

import pytest
from jinja2 import Template

from new_project import collect, package_name


@pytest.mark.parametrize("disabled", [False, "false"])
def test_local_defaults(
    monkeypatch: pytest.MonkeyPatch, *, disabled: bool | str
) -> None:
    """Six prompts suffice, even with a saved publication preference."""
    replies = iter(["Lumen Gallery", "Manage photos.", "", "", "", ""])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    result = collect(None, {"initialize_roborev": disabled, "create_github_repo": True})
    assert result["package_name"] == "lumen_gallery"
    assert result["cli_name"] == "lumen-gallery"
    assert result["license"] == "Apache-2.0"
    assert result["use_pydantic_settings"]
    assert result["log_to_file"]
    assert not result["create_github_repo"]
    assert not result["initialize_roborev"]


@pytest.mark.parametrize(
    ("visibility", "profile"), [("public", "minimal"), ("private", "lightweight")]
)
def test_saved_preferences(
    monkeypatch: pytest.MonkeyPatch, visibility: str, profile: str
) -> None:
    """A supplied title skips one prompt and saved preferences remain editable."""
    replies = iter(["A CLI.", "", visibility, "", "yes"])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    monkeypatch.setattr("shutil.which", lambda _: "/bin/gh")
    result = collect("LumenGallery", {"cli_profile": profile, "license": "MIT"})
    assert result["license"] == "MIT"
    assert result["create_github_repo"]
    assert result["make_github_repo_private"] == (visibility == "private")
    assert result["use_pydantic_settings"] == (profile == "lightweight")
    assert not result["log_to_file"]
    assert result["initialize_roborev"]


@pytest.mark.parametrize("title", ["123", "!", "class"])
def test_invalid_names(title: str) -> None:
    """Avoid generating unimportable packages."""
    with pytest.raises(ValueError, match="identifier"):
        package_name(title)


@pytest.mark.parametrize(
    ("handle", "publish", "valid"),
    [
        ("First Last", False, False),
        ("@octocat", "false", False),
        ("octo--cat", False, False),
        ("octocat", True, True),
        ("OctoCat", "true", True),
        ("someone-else", True, False),
        ("offline", True, False),
        ("missing", False, False),
        ("offline", "false", True),
        ("your_github_username", False, True),
        ("your_github_username", True, False),
    ],
)
def test_github_login(
    tmp_path: Path,
    template_root: Path,
    handle: str,
    *,
    publish: bool | str,
    valid: bool,
) -> None:
    """Run only the pre-generation hook with a simulated GitHub CLI."""
    gh = tmp_path / "gh"
    gh.write_text("""#!/bin/sh
case "$2" in
  user) [ "$TEST_LOGIN" = offline ] && exit 1; echo octocat ;;
  users/missing) echo 'gh: Not Found (HTTP 404)' >&2; exit 1 ;;
  *) exit 1 ;;
esac
""")
    gh.chmod(0o700)
    source = (template_root / "hooks/pre_gen_project.uv").read_text()
    script = tmp_path / "check.uv"
    script.write_text(
        Template(source).render(
            cookiecutter={
                "python_version_min": "3.13",
                "python_version_dev": "3.14",
                "python_version_max": "4.0",
                "github_username": handle,
                "create_github_repo": publish,
                "_github_enable_pages": False,
            }
        )
    )
    script.chmod(0o700)
    result = subprocess.run(
        [str(script)],
        check=False,
        capture_output=True,
        text=True,
        env={
            **os.environ,
            "TEST_LOGIN": handle,
            "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
        },
    )
    assert result.returncode == (0 if valid else 1), result.stdout + result.stderr
    assert "Traceback" not in result.stderr
