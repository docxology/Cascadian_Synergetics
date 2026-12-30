"""Repository-standard conformance tests.

These tests read real tracked files (no mocks, no network) and enforce the
docxology public-repository standard surfaces: required documentation,
manuscript file contracts, version consistency, and API/verification surfaces.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CHANGELOG.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "pyproject.toml",
    "docs/README.md",
    "docs/documentation-index.md",
    "docs/repository-standard.md",
    "docs/verification.md",
    "docs/manuscript/README.md",
    "docs/manuscript/config.yaml",
    "docs/manuscript/references.bib",
    "docs/api/README.md",
)

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
VERSION = re.compile(
    r"^(?:\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?|\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)$"
)


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def _manuscript_files(config_text: str) -> list[str]:
    files: list[str] = []
    in_files = False
    for line in config_text.splitlines():
        if re.match(r"^files:\s*$", line):
            in_files = True
            continue
        if in_files:
            if line.startswith((" ", "\t", "-")):
                match = re.match(r"^\s*-\s*[\"']?([^\"'\s#]+)[\"']?", line)
                if match:
                    files.append(match.group(1))
                continue
            if line.strip() and not line.lstrip().startswith("#"):
                break
    return files


def _paper_version(config_text: str) -> str | None:
    in_paper = False
    for line in config_text.splitlines():
        if re.match(r"^paper:\s*$", line):
            in_paper = True
            continue
        if in_paper:
            if line and not line.startswith((" ", "\t")):
                break
            match = re.match(r"^\s+version:\s*[\"']?([^\"'\s#]+)", line)
            if match:
                return match.group(1)
    return None


def test_required_files_exist() -> None:
    missing = [
        rel
        for rel in REQUIRED_FILES
        if not (ROOT / rel).is_file() or (ROOT / rel).stat().st_size == 0
    ]
    assert not missing, f"missing required standard files: {missing}"


def test_docs_layout_and_guides() -> None:
    for rel in (
        "docs",
        "docs/manuscript",
        "docs/api",
        "docs/guides",
        "tests",
        ".github/workflows",
    ):
        assert (ROOT / rel).is_dir(), rel
    guides = sorted((ROOT / "docs/guides").glob("*.md"))
    assert len(guides) >= 2, guides


def test_readme_mentions_standard_surfaces() -> None:
    text = _read("README.md").lower()
    for token in ("docs/", "test", "license", "citation"):
        assert token in text, f"README does not mention {token!r}"


def test_manuscript_contract() -> None:
    config = _read("docs/manuscript/config.yaml")
    assert "paper:" in config
    assert "title:" in config
    assert _paper_version(config), (
        "paper.version missing from docs/manuscript/config.yaml"
    )
    files = _manuscript_files(config)
    assert files, "config.yaml files list is empty"
    base = ROOT / "docs" / "manuscript"
    for name in files:
        path = (base / name).resolve()
        assert path.is_relative_to(base.resolve()), (
            f"section escapes manuscript dir: {name}"
        )
        assert path.is_file(), f"missing section: {name}"
        assert path.stat().st_size > 0, f"empty section: {name}"
        text = path.read_text(encoding="utf-8")
        assert not PLACEHOLDER.search(text), f"unresolved placeholder in {name}"


def test_version_consistency() -> None:
    project = tomllib.loads(_read("pyproject.toml")).get("project", {})
    version = project.get("version")
    assert isinstance(version, str), version
    assert VERSION.match(version), version
    citation = re.search(
        r'^version:\s*["\']?([^"\'\s#]+)', _read("CITATION.cff"), re.MULTILINE
    )
    assert citation is not None, "CITATION.cff version missing"
    assert citation.group(1) == version, f"CITATION.cff version != {version}"
    changelog = _read("CHANGELOG.md")
    headings = [
        m.group(1)
        for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
    ]
    released = [h for h in headings if h.lower() != "unreleased"]
    assert released, "CHANGELOG has no released version heading"
    assert released[0] == version, (
        f"newest CHANGELOG heading {released[:1]} != {version}"
    )
    config = _read("docs/manuscript/config.yaml")
    assert _paper_version(config), "manuscript paper.version missing"
    package_json = ROOT / "package.json"
    if package_json.is_file():
        assert (
            json.loads(package_json.read_text(encoding="utf-8")).get("version")
            == version
        )
    cargo = ROOT / "Cargo.toml"
    if cargo.is_file():
        match = re.search(
            r'^version\s*=\s*"([^"]+)"', cargo.read_text(encoding="utf-8"), re.MULTILINE
        )
        assert match is not None, "Cargo workspace version missing"
        assert match.group(1) == version, "Cargo workspace version != package version"


def test_workflow_pins_actions_and_documents_the_local_gate() -> None:
    path = ".github/workflows/ci.yml"
    jobs = yaml.safe_load(_read(path))["jobs"]
    steps = [step for job in jobs.values() for step in job.get("steps", [])]
    for entry in [*jobs.values(), *steps]:
        action = entry.get("uses")
        if action and not action.startswith("./"):
            assert re.fullmatch(r"[^@]+@[0-9a-f]{40}", action), action
    assert any(step.get("run") == "npm run ci" for step in steps)
    node, = [step for step in steps if step.get("uses", "").startswith("actions/setup-node@")]
    assert str(node["with"]["node-version"]) == "22"

    for doc in ("README.md", "AGENTS.md", "docs/development.md", "docs/verification.md"):
        text = _read(doc)
        assert path in text and "`npm run ci`" in text, doc
        assert "disabled" in text.lower(), doc
        assert not re.search(r"CI is local only|no (?:hosted|GitHub Actions) workflow", text, re.I), doc


def test_archive_identity_and_planned_build() -> None:
    archive = (ROOT / "docs/releases/v0.5.1/CITATION.cff").read_bytes()
    assert hashlib.sha256(archive).hexdigest() == "5141aff5608df45b02c1eb65c1bd32f878f0050fd27dc7cc563f344a331e780a"
    released = yaml.safe_load(archive)
    assert released["version"] == "0.5.1"
    assert released["doi"] == "10.5281/zenodo.24511763"
    current = yaml.safe_load(_read("CITATION.cff"))
    assert any(ref.get("doi") == released["doi"] and ref.get("version") == released["version"]
               for ref in current["references"])
    config = yaml.safe_load(_read("docs/manuscript/config.yaml"))
    publication = config["publication"]
    version = current["version"]
    assert config["paper"]["version"] == publication["intended_version"] == version
    assert _read("VERSION").strip() == version
    assert publication["release_status"] == "unreleased"
    assert {"doi", "version_doi", "version_record", "date_released"}.isdisjoint(publication)
    assert {"doi", "date-released", "identifiers"}.isdisjoint(current)
    assert "datePublished" not in json.loads(_read("codemeta.json"))
    assert {"doi", "publication_date", "related_identifiers"}.isdisjoint(json.loads(_read(".zenodo.json")))
    assert _read("CHANGELOG.md").count(f"## [{version}] (planned)") == 1


def test_calendar_and_manifest_drift(tmp_path: Path) -> None:
    filenames = ("pyproject.toml", "VERSION", "CITATION.cff", "package.json", "codemeta.json",
                 ".zenodo.json", "docs/manuscript/config.yaml", "CHANGELOG.md")
    current = _read("VERSION").strip()

    def check(version: str, mismatch: bool = False) -> int:
        for name in filenames:
            target = tmp_path / name
            target.parent.mkdir(exist_ok=True, parents=True)
            value = current if mismatch and name == "codemeta.json" else version
            target.write_text(_read(name).replace(current, value), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/check_versioning.py"), "--root", str(tmp_path)],
            capture_output=True, text=True,
        )
        assert "ok=" in result.stdout, result.stderr
        return result.returncode

    assert check("2027.01.02") == 0
    assert check("2027.12.20") == 0
    assert check("2027.02.29") == 1
    assert check("2027.1.2") == 1
    assert check("2027.01.02", mismatch=True) == 1


def test_api_and_verification_surfaces() -> None:
    assert (ROOT / "docs/api/README.md").read_text(encoding="utf-8").strip()
    assert (ROOT / "docs/verification.md").read_text(encoding="utf-8").strip()
    workflow_dir = ROOT / ".github/workflows"
    workflows = list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
    assert workflows, "no CI workflow"
    assert any("test" in p.read_text(encoding="utf-8").lower() for p in workflows)
