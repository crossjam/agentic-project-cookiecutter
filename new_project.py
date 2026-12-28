"""Short interactive setup for a project from this checkout."""

import argparse
import json
import keyword
import re
import shutil
import unicodedata
from pathlib import Path

from cookiecutter.config import get_user_config
from cookiecutter.exceptions import CookiecutterException
from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parent
PROFILES = {
    "standard": "settings and file logging",
    "lightweight": "settings only",
    "minimal": "neither",
}


def package_name(title: str) -> str:
    """Derive a portable Python identifier from a display name."""
    ascii_name = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", ascii_name)
    name = re.sub("[^a-z0-9]+", "_", words.lower()).strip("_")
    if not name.isidentifier() or keyword.iskeyword(name):
        msg = "Use a name starting with a letter that yields a valid Python identifier."
        raise ValueError(msg)
    return name


def ask(label: str, default: str = "", choices: tuple[str, ...] = ()) -> str:
    """Accept an option by name or number, or a single line of project text."""
    if choices:
        for number, option in enumerate(choices, 1):
            detail = f" ({PROFILES[option]})" if option in PROFILES else ""
            if option == "GPL-3.0":
                detail = " (GNU GPLv3)"
            print(f"  {number}. {option}{detail}")  # noqa: T201
        if default not in choices:
            default = choices[0]
    suffix = f" [{default}]" if default else ""
    while True:
        answer = input(f"{label}{suffix}: ").strip() or default
        if not choices:
            if answer and not any(tag in answer for tag in ("{{", "{%", "{#")):
                return answer
        else:
            for number, choice in enumerate(choices, 1):
                if answer.lower() in (str(number), choice.lower()):
                    return choice
        print("Enter a valid value.")  # noqa: T201


def confirm_review(*, default: bool) -> bool:
    """Require an explicit yes or no when overriding the roborev preference."""
    hint = "Y/n" if default else "y/N"
    while True:
        reply = input(f"Install roborev hooks and start daemon [{hint}]: ").strip()
        if not reply:
            return default
        if reply.lower() in {"y", "yes", "n", "no"}:
            return reply.lower().startswith("y")


def collect(title: str | None, defaults: dict) -> dict:
    """Keep repository publication explicit even with personal defaults."""
    title = title.strip() if title else ask("Project name")
    if any(tag in title for tag in ("{{", "{%", "{#")):
        msg = "Project names cannot contain template expressions."
        raise ValueError(msg)
    package = package_name(title)
    description = ask(
        "Short description", defaults.get("project_short_description", "")
    )
    config = json.loads((ROOT / "cookiecutter.json").read_text())
    licenses = tuple(item for item in config["license"] if item != "no-license")
    license_id = ask("License", defaults.get("license", licenses[0]), licenses)
    visibility = ask("GitHub repository", "local", ("local", "private", "public"))
    if visibility != "local" and not shutil.which("gh"):
        msg = "Install gh and run gh auth login before creating a repository."
        raise ValueError(msg)
    profile = ask(
        "CLI profile", defaults.get("cli_profile", "standard"), tuple(PROFILES)
    )
    review = str(defaults.get("initialize_roborev", False)).lower()
    return {
        "project_name": title,
        "package_name": package,
        "cli_name": package.replace("_", "-"),
        "project_short_description": description,
        "license": license_id,
        "create_github_repo": visibility != "local",
        "make_github_repo_private": visibility == "private",
        "_github_enable_pages": False,
        "use_pydantic_settings": profile != "minimal",
        "log_to_file": profile == "standard",
        "initialize_roborev": confirm_review(default=review in {"true", "yes", "1"}),
    }


def main() -> None:
    """Run the wizard and summarize the rendered configuration."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", nargs="?", help="Project name, e.g. 'Lumen Gallery'")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=ROOT.parent,
        help="Parent directory for the project (default: sibling)",
    )
    args = parser.parse_args()
    try:
        answers = collect(args.title, get_user_config()["default_context"])
        project = Path(
            cookiecutter(
                str(ROOT),
                no_input=True,
                extra_context=answers,
                output_dir=args.output_dir,
            )
        )
    except (ValueError, CookiecutterException) as error:
        parser.error(str(error))
    except (EOFError, KeyboardInterrupt):
        parser.exit(1, "\nCancelled.\n")
    info = json.loads((project / ".cookiecutter.json").read_text())
    repository = info["repository"] if answers["create_github_repo"] else "local"
    print(  # noqa: T201
        f"\n{info['project_name']} · {info['license']}\n"
        f"Directory: {project}\n"
        f"Package: {info['package_name']}  CLI: {info['cli_name']}\n"
        f"Python: >={info['python_version_min']},<{info['python_version_max']} "
        f"(dev {info['python_version_dev']}) · uv\n"
        f"CI: {info['python_testing_matrix']} on {info['os_testing_matrix']}\n"
        f"Docs: {info['mkdocs_theme']}\n"
        f"roborev setup requested: {info['initialize_roborev']}\n"
        f"Repository requested: {repository}"
    )


if __name__ == "__main__":
    main()
