"""Render selected regions of supplied PDFs locally; physical pages are 1-based."""

from pathlib import Path
import json

import pymupdf


ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "page_checks"
SELECTIONS = [
    ("Prochorov-Thesis.pdf", 61, (0.13, 0.22, 0.90, 0.50), "obstruction_matrix"),
    ("Prochorov-Thesis.pdf", 61, (0.13, 0.67, 0.91, 0.77), "remark_2_2_27"),
    ("Hub.pdf", 140, (0.19, 0.48, 0.70, 0.83), "figure_10_8_1"),
    ("MPR.pdf", 15, (0.32, 0.56, 0.69, 0.68), "pullback_diagram"),
    ("HSS.pdf", 4, (0.16, 0.18, 0.89, 0.49), "equivalence_diagram_1"),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for filename, physical_page, bounds, label in SELECTIONS:
        with pymupdf.open(ROOT / "references" / filename) as pdf:
            page = pdf[physical_page - 1]
            w, h = page.rect.width, page.rect.height
            clip = pymupdf.Rect(bounds[0] * w, bounds[1] * h,
                                bounds[2] * w, bounds[3] * h)
            destination = OUT / f"{Path(filename).stem}_p{physical_page:04d}_{label}.png"
            page.get_pixmap(dpi=350, clip=clip, alpha=False).save(destination)
            manifest.append({"pdf": filename, "physical_page": physical_page,
                             "normalized_crop": bounds, "dpi": 350,
                             "output": destination.name})
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {len(manifest)} local PDF crops to {OUT}")


if __name__ == "__main__":
    main()
