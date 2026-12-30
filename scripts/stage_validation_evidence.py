#!/usr/bin/env python3
"""Register figure accessibility metadata and formal references for Template."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "manuscript"
OUTPUT = ROOT / "output"
FIGURE = re.compile(r"^!\[(.+)\]\(([^)\s]+)\)\{#(fig:[\w:-]+)", re.MULTILINE)
FORMAL = re.compile(r"^:{3,}\s*\{[^}\n]*#((?:def|prop|rem|thm|lem|cor|ex|claim|ax):[\w:-]+)", re.MULTILINE)


def write_json(path: Path, content: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def measurements() -> dict:
    """Recompute evidence from the hydrated tokens, the paper and its two frames."""
    from PIL import Image

    tokens = json.loads((OUTPUT / "data/manuscript_variables.json").read_text(encoding="utf-8"))
    scalars = {
        key: json.loads(value)
        for key, value in tokens.items()
        if re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?", value)
    }
    if any(str(number) != tokens[key] for key, number in scalars.items()):
        raise ValueError("A measured token lost precision")

    # The paper prints the three basis vectors as matrix rows.
    geometry = (SOURCE / "05_geometry.md").read_text(encoding="utf-8")
    matrix, = re.findall(r"B = \\begin\{pmatrix\}(.+?)\\end\{pmatrix\}", geometry)
    rows = [[int(entry) for entry in row.split("&")] for row in matrix.split("\\\\")]
    (a, b, c), (d, e, f), (g, h, i) = rows
    determinant = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    divisor = math.factorial(len(rows))
    if determinant != scalars["LATTICE_DET"] or str(divisor) + r"\sqrt{2}" not in geometry:
        raise ValueError("Lattice determinant or simplex denominator differs from the paper")

    chapter = (SOURCE / "07_cascadia.md").read_text(encoding="utf-8")
    bibliography = (SOURCE / "references.bib").read_text(encoding="utf-8")
    if "[@satake1996]" not in chapter or "satake1996," not in bibliography:
        raise ValueError("Missing citation for the earthquake year")
    year = int(tokens["CASCADIA_QUAKE_DATE"].split()[-1])

    images = ROOT / "docs/images"
    sizes = {}
    for shot in json.loads((images / "screenshots.json").read_text(encoding="utf-8"))["shots"]:
        file = images / shot["file"]
        viewport = shot["viewport"]
        if hashlib.sha256(file.read_bytes()).hexdigest() != shot["sha256"]:
            raise ValueError(f"Frame digest changed for {file.name}")
        with Image.open(file) as image:
            if image.size != tuple(viewport[key] * viewport["scale"] for key in ("width", "height")):
                raise ValueError(f"Frame dimensions changed for {file.name}")
            sizes[file.name] = {"width": image.width, "height": image.height}

    return {
        "typed_native_tokens": scalars,
        "basis": rows,
        "determinant": determinant,
        "simplex_denominator_factor": divisor,
        "cited_year_satake1996": year,
        "published_screenshot_sizes": sizes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-measurements", action="store_true", help="Refresh the tracked measurement record")
    args = parser.parse_args()
    record = ROOT / "data/manuscript_measurements.json"
    values = measurements()
    if args.write_measurements:
        write_json(record, values)
    if not record.is_file() or record.read_text(encoding="utf-8") != json.dumps(values, ensure_ascii=False, indent=2) + "\n":
        raise ValueError("Stale measurement record. Review the inputs before running with --write-measurements.")

    alt_path = SOURCE / "figure_alt.json"
    alternatives = json.loads(alt_path.read_text(encoding="utf-8"))
    if not isinstance(alternatives, dict):
        raise ValueError(f"{alt_path.name} must be a JSON object keyed by figure label")

    figures, claims = [], []
    for section in sorted(SOURCE.glob("[0-9]*.md")):
        rendered = (OUTPUT / "manuscript" / section.name).read_text(encoding="utf-8")
        for caption, target, label in FIGURE.findall(rendered):
            filename = Path(target).name
            if not (OUTPUT / "figures" / filename).is_file():
                raise FileNotFoundError(f"{label} cites a missing figure: {filename}")
            alt_text = alternatives.get(label)
            if not isinstance(alt_text, str) or not alt_text.strip():
                raise ValueError(f"{label} needs nonblank alt text in {alt_path.name}")
            figures.append({
                "label": label,
                "filename": filename,
                "caption": caption,
                "alt_text": alt_text.strip(),
            })
        for label in FORMAL.findall(section.read_text(encoding="utf-8")):
            source = section.relative_to(ROOT).as_posix()
            claims.append({
                "claim_id": label,
                "kind": "citation",
                "value": label,
                "artifact_path": source,
                "source": f"{source} #{label}",
            })

    if not figures or not claims:
        raise ValueError("the manuscript must declare figures and formal statements")
    unused = alternatives.keys() - {figure["label"] for figure in figures}
    if unused:
        raise ValueError(f"{alt_path.name} contains unused figure labels: {', '.join(sorted(unused))}")
    write_json(OUTPUT / "figures" / "figure_registry.json", {"figures": figures})
    write_json(OUTPUT / "data" / "manuscript_claim_ledger.json", {"claims": claims})
    print(f"Registered {len(figures)} figures and {len(claims)} formal references")


if __name__ == "__main__":
    main()
