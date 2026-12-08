"""Verify a frozen journal edition's hashes, native text, bounds and navigation."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

import fitz


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compact(value: str) -> str:
    return re.sub(r"\s+", "", value)


def reading_text(page) -> str:
    return "".join(
        span["text"]
        for block in page.get_text("dict", sort=True)["blocks"]
        for line in block.get("lines", [])
        for span in line["spans"]
        if span["bbox"][3] < page.rect.height - 34
    )


def audit(directory: Path) -> dict:
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    raw = json.loads((directory / "manuscript.json").read_text(encoding="utf-8"))
    for file, expected in [
        ("journal.pdf", manifest["pdfSha256"]), ("manuscript.json", manifest["manuscriptSha256"]),
        ("renderer.py", manifest["rendererSha256"]),
        *[(row["frozenPath"], row["sha256"]) for row in manifest["sources"]],
    ]:
        path = (directory / file).resolve(strict=True)
        if not path.is_relative_to(directory.resolve()) or digest(path) != expected:
            raise ValueError(f"Frozen file mismatch: {file}")
    pages = manifest["pageMap"]
    entries = {row["id"]: row for row in raw["entries"]}
    order = manifest["entryOrder"]
    if set(order) != set(entries) or len(order) != len(entries):
        raise ValueError("Page map and manuscript entry membership differ.")
    if set(pages) != set(order) | {"timeline"}:
        raise ValueError("Missing or unexpected destination.")
    with fitz.open(directory / "journal.pdf") as document:
        starts = [pages[eid] for eid in order]
        if starts != sorted(set(starts)) or min(starts) <= pages["timeline"]:
            raise ValueError("Invalid timeline or entry page sequence.")
        expected_links = {}
        for eid in order:
            expected_links[pages[eid] - 1] = expected_links.get(pages[eid] - 1, 0) + 1
        actual_links = {}
        timeline_sequence = []
        back_links = 0
        for index, page in enumerate(document):
            if not page.get_text().strip():
                raise ValueError(f"Empty or unsearchable page {index + 1}.")
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        if not page.rect.contains(fitz.Rect(span["bbox"]) + (-1, -1, 1, 1)):
                            raise ValueError(f"Text extends outside page {index + 1}: {span['text']!r}")
            for link in page.get_links():
                destination = link.get("page", -1)
                if link["kind"] == fitz.LINK_NAMED:
                    if isinstance(destination, str) and destination.isdecimal() and link.get("view") == "Fit":
                        # MuPDF exposes ReportLab's /Fit destination as a one-based
                        # numeric string, not an ordinary zero-based LINK_GOTO page.
                        destination = int(destination) - 1
                    else:
                        name = link.get("nameddest") or link.get("name")
                        destination = document.resolve_link(f"#{name}")[0] if name else -1
                if link["kind"] not in (fitz.LINK_GOTO, fitz.LINK_NAMED) or not 0 <= destination < len(document):
                    raise ValueError("Unexpected external or unresolved PDF link.")
                if not page.rect.contains(link["from"]):
                    raise ValueError("Link annotation extends outside page.")
                if pages["timeline"] - 1 <= index < starts[0] - 1:
                    # A wrapped paragraph can produce several rectangles for one destination.
                    actual_links.setdefault(destination, set()).add(index)
                    if not timeline_sequence or timeline_sequence[-1] != destination:
                        timeline_sequence.append(destination)
                else:
                    if destination != pages["timeline"] - 1:
                        raise ValueError("Entry return link misses the timeline.")
                    back_links += 1
            for image in page.get_images():
                if image[2] <= 0 or image[3] <= 0:
                    raise ValueError("Invalid embedded image dimensions.")
        if (set(actual_links) != set(expected_links) or back_links != len(order)
                or timeline_sequence != [pages[eid] - 1 for eid in order]):
            raise ValueError("Timeline destinations or per-entry return links are incomplete.")
        for position, eid in enumerate(order):
            first = pages[eid] - 1
            last = pages[order[position + 1]] - 1 if position + 1 < len(order) else len(document)
            content = compact("".join(reading_text(document[index]) for index in range(first, last)))
            entry = entries[eid]
            expected = [entry["heading"], *entry["paragraphs"]]
            expected += [item["caption"] for item in entry.get("images", [])]
            for value in expected:
                if compact(value) not in content:
                    raise ValueError(f"Entry text missing or reordered inside {eid}: {value[:70]!r}")
        return {
            "state": "native-checks-passed", "pdfSha256": manifest["pdfSha256"],
            "pages": len(document), "entries": len(order), "timelineDestinations": len(actual_links),
            "returnLinks": back_links,
            "checks": ["frozen hashes", "entry text survival", "native text bounds", "exact destination pages"],
            "visualReview": "not-performed-by-this-tool", "semanticTruth": "not-established-by-this-tool",
            "accessibilityConformance": "not-established",
        }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition_dir", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.edition_dir.resolve()), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Journal audit failed: {exc}\n")


if __name__ == "__main__":
    main()
