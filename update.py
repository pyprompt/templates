"""Updates templates.json from the demos and packages themselves: each entry moves to its repository's
newest version tag, and takes its summary, title, colour, symbol, minimum app version and platforms from
that tag's pyproject.toml.

    python3 update.py

Prints what changed and leaves the file alone when nothing did. Uses GITHUB_TOKEN when it's set.
"""
import base64
import json
import os
import re
import sys
import tomllib
import urllib.request
from pathlib import Path

FILE = Path(__file__).with_name("templates.json")


def api(path: str):
    request = urllib.request.Request(f"https://api.github.com/{path}", headers={"Accept": "application/vnd.github+json"})
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def newest_tag(repo: str) -> str | None:
    """The highest `v1.2.3` or `1.2.3` tag."""
    versions = []
    for tag in api(f"repos/{repo}/tags?per_page=100"):
        if match := re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", tag["name"]):
            versions.append((tuple(map(int, match.groups())), tag["name"]))
    return max(versions)[1] if versions else None


def pinned_alpha(ref: str | None, newest: str | None) -> bool:
    """Whether `ref` is an alpha, beta or candidate, such as `v1.2.3a1`, of a version not tagged yet."""
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:a|b|rc)\d+", ref or "")
    return bool(match) and (newest is None or tuple(map(int, match.groups())) > tuple(map(int, newest.lstrip("v").split("."))))


def project(repo: str, ref: str) -> dict:
    content = api(f"repos/{repo}/contents/pyproject.toml?ref={ref}")["content"]
    return tomllib.loads(base64.b64decode(content).decode())


def minimum(specifier: str | None) -> str | None:
    """`2.5.1` from `requires-version = ">=2.5.1"`; None for any other specifier."""
    if specifier and (match := re.fullmatch(r"\s*>=\s*([0-9][0-9.]*)\s*", specifier)):
        return match.group(1)
    return None


def symbol(icon: str | None) -> str | None:
    """`[tool.pyprompt]`'s `icon` when it's an SF Symbol's name rather than an image file."""
    if icon and not re.search(r"\.(png|jpe?g|heic)$", icon, re.IGNORECASE):
        return icon
    return None


def update(template: dict) -> list[str]:
    repo = template["repo"]
    if "/" not in repo or repo.startswith("http"):
        return []
    ref = newest_tag(repo)
    if pinned_alpha(template.get("ref"), ref):
        ref = template["ref"]
    if ref is None:
        print(f"warning: {repo} has no version tag; kept {template.get('ref')}", file=sys.stderr)
        return []
    settings = project(repo, ref)
    tool = settings.get("tool", {}).get("pyprompt", {})
    wanted = {
        "ref": ref,
        "summary": settings.get("project", {}).get("description"),
        "title": tool.get("name"),
        "color": tool.get("color"),
        "symbol": symbol(tool.get("icon")),
        "requires": minimum(tool.get("requires-version")) or tool.get("requires"),
        "platforms": tool.get("platforms"),
    }
    changes = []
    for key, value in wanted.items():
        if value is not None and template.get(key) != value:
            changes.append(f"{template.get('title', repo)}: {key} {template.get(key)!r} -> {value!r}")
            template[key] = value
    return changes


def main() -> None:
    catalog = json.loads(FILE.read_text())
    entries = catalog["templates"] + catalog.get("packages", [])
    changes = [change for entry in entries for change in update(entry)]
    # Once an alpha's version is out, its entry is the same as the one for older versions of PyPrompt.
    listed = {(entry["repo"], entry.get("ref")): entry for entry in reversed(catalog["templates"])}
    catalog["templates"] = [entry for entry in catalog["templates"] if listed[entry["repo"], entry.get("ref")] is entry]
    if changes:
        FILE.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
    print("\n".join(changes) or "no changes")


if __name__ == "__main__":
    main()
