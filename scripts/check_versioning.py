#!/usr/bin/env python3
"""Check version consistency across pyproject, CITATION.cff, CHANGELOG, and package."""

from __future__ import annotations

import argparse
import json
import re
import tomllib
from datetime import date
from pathlib import Path

import yaml


def is_calver(value: str) -> bool:
    """Accept zero-padded Gregorian dates only."""
    if not re.fullmatch(r"[0-9]{4}\.[0-9]{2}\.[0-9]{2}", value):
        return False
    try:
        date.fromisoformat(value.replace(".", "-"))
    except ValueError:
        return False
    return True


_CITATION_VERSION = re.compile(r'^version:\s*["\']?([^"\'\s#]+)', re.MULTILINE)
_PACKAGE_VERSION = re.compile(r'^__version__\s*=\s*["\']([^"\']+)["\']', re.MULTILINE)
_CHANGELOG_HEADING = re.compile(r"^##\s+\[?([^\]\s]+)\]?", re.MULTILINE)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def pyproject_version(root: Path) -> str | None:
    try:
        data = tomllib.loads(_read(root / "pyproject.toml"))
    except tomllib.TOMLDecodeError:
        return None
    project = data.get("project")
    return (
        project.get("version")
        if isinstance(project, dict) and isinstance(project.get("version"), str)
        else None
    )


def package_version(root: Path) -> tuple[str | None, str | None]:
    src = root / "src"
    if not src.is_dir():
        return None, None
    for candidate in sorted(p for p in src.iterdir() if p.is_dir()):
        init = candidate / "__init__.py"
        if init.is_file():
            match = _PACKAGE_VERSION.search(_read(init))
            if match:
                return candidate.name, match.group(1)
    return None, None


def changelog_versions(root: Path) -> list[str]:
    versions: list[str] = []
    for match in _CHANGELOG_HEADING.finditer(_read(root / "CHANGELOG.md")):
        value = match.group(1).strip()
        if value.lower() != "unreleased":
            versions.append(value)
    return versions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)
    root = args.root.resolve()
    recorded = pyproject_version(root)
    failures: list[str] = []
    lines: list[str] = []

    def check(name: str, ok: bool, detail: str) -> None:
        lines.append(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        if not ok:
            failures.append(name)

    check("versioning.pyproject", bool(recorded), f"pyproject version: {recorded!r}")
    check(
        "versioning.format",
        is_calver(recorded or ""),
        f"expected a YYYY.MM.DD date, found {recorded!r}",
    )
    cited_match = _CITATION_VERSION.search(_read(root / "CITATION.cff"))
    cited = cited_match.group(1) if cited_match else None
    check("versioning.citation", cited == recorded, f"CITATION.cff version: {cited!r}")
    for filename in ("package.json", "codemeta.json", ".zenodo.json"):
        version = json.loads(_read(root / filename)).get("version")
        check(f"versioning.{filename}", version == recorded, f"{filename} version: {version!r}")
    version = _read(root / "VERSION").strip()
    check("versioning.VERSION", version == recorded, f"VERSION: {version!r}")
    config = yaml.safe_load(_read(root / "docs/manuscript/config.yaml"))
    for part, key in (("paper", "version"), ("publication", "intended_version")):
        value = config[part].get(key)
        check(f"versioning.{part}", value == recorded, f"{part}.{key}: {value!r}")
    pkg_name, pkg_ver = package_version(root)
    if pkg_name is not None:
        check(
            "versioning.package",
            pkg_ver == recorded,
            f"{pkg_name}.__version__={pkg_ver!r} vs pyproject {recorded!r}",
        )
    versions = changelog_versions(root)
    newest = versions[0] if versions else None
    check(
        "versioning.changelog.latest",
        newest == recorded,
        f"newest CHANGELOG version {newest!r} vs pyproject {recorded!r}",
    )
    for line in lines:
        print(line)
    print(f"version={recorded!r} ok={not failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
