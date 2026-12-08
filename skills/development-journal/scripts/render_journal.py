"""Render a reviewed, source-backed manuscript into a new local PDF edition."""

from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta, timezone
import hashlib
import html
from io import BytesIO
import json
from pathlib import Path
import re
import shutil

import reportlab
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Flowable, Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer,
)


IDENTIFIER = re.compile(r"[a-z][a-z0-9-]{0,79}\Z")
STAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:\d{2})\Z")
PAGE_WIDTH, PAGE_HEIGHT = A5
MARGIN = 39
INK = colors.HexColor("#253b35")
ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".csv", ".png", ".jpg", ".jpeg"}
BLOCKED_PARTS = {".git", ".venv", "node_modules", "inbox", "social", "secrets"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string.")
    if any(ord(char) < 32 and char != "\n" for char in value):
        raise ValueError(f"{field} contains unsupported control characters.")
    return value


def identifier(value: object) -> str:
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"Invalid stable ID: {value!r}")
    return value


def array(value: object, field: str, *, nonempty: bool = True) -> list:
    if not isinstance(value, list) or (nonempty and not value):
        raise ValueError(f"{field} must be {'a nonempty' if nonempty else 'an'} array.")
    return value


def keys(row: object, required: set[str], optional: set[str], field: str) -> dict:
    if not isinstance(row, dict) or not required <= row.keys() or row.keys() - required - optional:
        raise ValueError(f"{field}: required keys {sorted(required)}; optional {sorted(optional)}.")
    return row


def offset(value: object) -> timezone:
    if not isinstance(value, str) or not re.fullmatch(r"[+-]\d{2}:\d{2}", value):
        raise ValueError("displayOffset must be an explicit offset, for example +05:30.")
    hours, minutes = map(int, value[1:].split(":"))
    if hours > 14 or minutes > 59 or (hours == 14 and minutes):
        raise ValueError("displayOffset is outside the supported +/-14:00 range.")
    delta = timedelta(hours=hours, minutes=minutes)
    return timezone(delta if value[0] == "+" else -delta)


def aware(value: object) -> datetime:
    if not isinstance(value, str) or not STAMP.fullmatch(value):
        raise ValueError(f"Expected an offset-aware timestamp, found {value!r}.")
    if not value.endswith("Z"):
        offset(value[-6:])
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if abs(parsed.utcoffset()) > timedelta(hours=14):
        raise ValueError("Timestamp offset outside +/-14 hours.")
    return parsed


def source_file(root: Path, value: object) -> Path:
    name = text(value, "source.path")
    if "://" in name:
        raise ValueError("Sources must be explicit local files, not URLs.")
    relative = Path(name.replace("\\", "/"))
    if relative.is_absolute() or re.match(r"^[A-Za-z]:", name) or ".." in relative.parts:
        raise ValueError("Source paths must be relative to source-root without traversal.")
    path = (root / relative).resolve(strict=True)
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("Source escapes source-root or is not a regular file.")
    for candidate in (relative, path.relative_to(root)):
        if any(part.lower() in BLOCKED_PARTS or part.lower().startswith(".env") for part in candidate.parts):
            raise ValueError("Credential, repository internals, social and inbox sources are excluded.")
    if path.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ValueError("Source type is not in the explicit text/raster allowlist.")
    return path


def validate(raw: dict, root: Path) -> tuple[dict, list[dict], dict[str, tuple[Path, bytes]]]:
    keys(raw, {"schemaVersion", "title", "subtitle", "author", "edition", "audience",
               "displayOffset", "cutoff", "scopeNote", "sources", "coverage", "entries"}, set(), "manuscript")
    if type(raw["schemaVersion"]) is not int or raw["schemaVersion"] != 1:
        raise ValueError("Only manuscript schemaVersion 1 is supported.")
    for field in ("title", "subtitle", "author", "scopeNote"):
        text(raw[field], field)
    identifier(raw["edition"])
    if raw["audience"] not in ("private-local", "fictional-demo"):
        raise ValueError("Audience must be private-local or fictional-demo; no automatic publication.")
    zone = offset(raw["displayOffset"])
    cutoff = aware(raw["cutoff"])
    sources: dict[str, tuple[Path, bytes]] = {}
    for source in array(raw["sources"], "sources"):
        keys(source, {"id", "path", "description"}, set(), "source")
        sid = identifier(source["id"])
        if sid in sources:
            raise ValueError(f"Duplicate source ID: {sid}")
        text(source["description"], "source.description")
        path = source_file(root, source["path"])
        sources[sid] = (path, path.read_bytes())
    entries = []
    seen = set()
    referenced = set()
    for entry in array(raw["entries"], "entries"):
        keys(entry, {"id", "when", "heading", "paragraphs", "evidence", "capabilities"},
             {"images"}, "entry")
        eid = identifier(entry["id"])
        if eid in seen:
            raise ValueError(f"Duplicate entry ID: {eid}")
        seen.add(eid)
        text(entry["heading"], "entry.heading")
        for paragraph in array(entry["paragraphs"], "paragraphs"):
            text(paragraph, "paragraph")
        when = entry["when"]
        moment = None
        day = None
        if when is not None:
            if isinstance(when, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", when):
                day = date.fromisoformat(when)
                if day > cutoff.astimezone(zone).date():
                    raise ValueError("Date-only entry is after the declared cutoff.")
                label = f"{day:%d %B %Y} - time unknown"
            else:
                moment = aware(when)
                if moment > cutoff:
                    raise ValueError("Entry timestamp is after the declared cutoff.")
                local = moment.astimezone(zone)
                day = local.date()
                # Preserve declared precision, including seconds/fractions when supplied.
                precision = "microseconds" if "." in when else "seconds" if when[16:17] == ":" else "minutes"
                label = local.isoformat(sep=" ", timespec=precision)
                if precision == "microseconds":
                    digits = len(re.search(r"\.(\d+)", when).group(1))
                    label = re.sub(r"(\.\d{" + str(digits) + r"})\d*(?=[+-]\d{2}:\d{2}$)", r"\1", label)
        else:
            label = "Date and time unknown"
        for evidence in array(entry["evidence"], "evidence"):
            keys(evidence, {"sourceId", "locator"}, set(), "evidence")
            if evidence["sourceId"] not in sources:
                raise ValueError(f"Unknown evidence source: {evidence['sourceId']}")
            text(evidence["locator"], "evidence.locator")
            referenced.add(evidence["sourceId"])
        for capability in array(entry["capabilities"], "capabilities", nonempty=False):
            keys(capability, {"state", "text"}, set(), "capability")
            if capability["state"] not in {"planned", "implemented", "verified", "accepted", "withdrawn"}:
                raise ValueError("Unknown capability evidence state.")
            text(capability["text"], "capability.text")
        for image in array(entry.get("images", []), "images", nonempty=False):
            keys(image, {"sourceId", "caption", "alt"}, set(), "image")
            if image["sourceId"] not in sources or sources[image["sourceId"]][0].suffix.lower() not in {".png", ".jpg", ".jpeg"}:
                raise ValueError("Images must reference an allowlisted local raster source.")
            text(image["caption"], "image.caption")
            text(image["alt"], "image.alt")
            referenced.add(image["sourceId"])
        entries.append(dict(entry, label=label, day=day, moment=moment))
    # Whole-day uncertainty overlaps timed events on that date: put it in a labelled
    # group after them, without manufacturing midnight or an intra-day sequence.
    entries.sort(key=lambda e: (
        e["day"] or date.min, e["moment"] is not None,
        e["moment"] or datetime.min.replace(tzinfo=timezone.utc), e["id"],
    ), reverse=True)
    covered = set()
    for row in array(raw["coverage"], "coverage"):
        keys(row, {"sourceId", "locator", "entryIds", "note"}, set(), "coverage")
        if row["sourceId"] not in sources:
            raise ValueError("Coverage references an unknown source.")
        text(row["locator"], "coverage.locator")
        text(row["note"], "coverage.note")
        for eid in array(row["entryIds"], "coverage.entryIds", nonempty=False):
            if eid not in seen:
                raise ValueError("Coverage references an unknown entry.")
        if row["entryIds"]:
            for eid in row["entryIds"]:
                entry = next(item for item in entries if item["id"] == eid)
                if not any(item["sourceId"] == row["sourceId"] for item in entry["evidence"]):
                    raise ValueError("Coverage inclusion is missing matching entry evidence.")
        covered.add(row["sourceId"])
    if covered != sources.keys() or referenced != sources.keys():
        # A wholly omitted source may be declared only in coverage.
        omitted = {row["sourceId"] for row in raw["coverage"] if not row["entryIds"]}
        if covered != sources.keys() or referenced | omitted != sources.keys():
            raise ValueError("Every source needs explicit included or omitted coverage.")
    return raw, entries, sources


def fonts() -> None:
    root = Path(reportlab.__file__).parent / "fonts"
    for name, file in (("Diary", "Vera.ttf"), ("DiaryBold", "VeraBd.ttf"),
                       ("DiaryItalic", "VeraIt.ttf"), ("DiaryBoldItalic", "VeraBI.ttf")):
        if name not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont(name, str(root / file)))
    pdfmetrics.registerFontFamily("Diary", normal="Diary", bold="DiaryBold",
                                 italic="DiaryItalic", boldItalic="DiaryBoldItalic")


def check_glyphs(values: list[str]) -> None:
    supported = pdfmetrics.getFont("Diary").face.charToGlyph
    missing = {char for value in values for char in value if char != "\n" and ord(char) not in supported}
    if missing:
        codes = ", ".join(f"U+{ord(char):04X}" for char in sorted(missing))
        raise ValueError(f"Bundled font lacks glyphs ({codes}); transliterate explicitly, never drop text.")


class Destination(Flowable):
    def __init__(self, name: str, page_map: dict):
        super().__init__()
        self.name = name
        self.page_map = page_map
        self.width = self.height = 0

    def draw(self) -> None:
        self.canv.bookmarkPage(self.name)
        self.page_map[self.name] = self.canv.getPageNumber()


def escaped(value: str) -> str:
    return html.escape(value, quote=True).replace("\n", "<br/>")


def render_pdf(raw: dict, entries: list[dict], sources: dict, target: Path) -> dict:
    fonts()
    visible = [raw[key] for key in ("title", "subtitle", "author", "scopeNote")]
    for entry in entries:
        visible += [entry["heading"], entry["label"], *entry["paragraphs"]]
        visible += [item["caption"] for item in entry.get("images", [])]
    check_glyphs(visible)
    body = ParagraphStyle("DiaryBody", fontName="Diary", fontSize=10.4, leading=16.5,
                          textColor=INK, spaceAfter=11, splitLongWords=True,
                          allowWidows=0, allowOrphans=0, alignment=TA_LEFT)
    small = ParagraphStyle("DiarySmall", parent=body, fontSize=8, leading=12, spaceAfter=8)
    heading = ParagraphStyle("DiaryHeading", parent=body, fontName="DiaryBold",
                             fontSize=21, leading=27, spaceAfter=17, keepWithNext=True)
    title = ParagraphStyle("DiaryTitle", parent=heading, fontSize=29, leading=36)
    rubric = ParagraphStyle("DiaryRubric", parent=small, fontName="DiaryBold",
                            textColor=colors.HexColor("#68614d"), spaceAfter=10, keepWithNext=True)
    page_map: dict[str, int] = {}
    p = lambda value, style=body: Paragraph(escaped(value), style)
    story = [
        Spacer(1, 42), p("THE DEVELOPMENT NOTEBOOK", rubric),
        p(raw["title"], title), p(raw["subtitle"]), Spacer(1, 15),
        p(f"Written by {raw['author']}", small),
        p(f"Edition {raw['edition']} | {raw['audience']}", small),
        p(f"Evidence cutoff: {raw['cutoff']}", small),
        Spacer(1, 17), p(raw["scopeNote"]),
        p("Start with the latest day. Follow the timeline whenever you want to go back.", small),
        PageBreak(), Destination("timeline", page_map), p("A timeline, not an index", heading),
        p(f"Newest days first. Times use UTC{raw['displayOffset']}. "
          "Time-unknown entries follow timed entries on the same day as an unordered group; "
          "undated entries come last. Equal timestamps do not imply a known sequence.", small),
    ]
    for entry in entries:
        story.append(Paragraph(
            f'<a href="#{entry["id"]}" color="#205c4e"><b>{escaped(entry["label"])}</b>'
            f'<br/>{escaped(entry["heading"])}</a>', body))
    for entry in entries:
        story += [PageBreak(), Destination(entry["id"], page_map),
                  p(entry["label"], rubric), p(entry["heading"], heading)]
        story += [p(value) for value in entry["paragraphs"]]
        for image in entry.get("images", []):
            picture = Image(BytesIO(sources[image["sourceId"]][1]))
            factor = min((PAGE_WIDTH - 2 * MARGIN) / picture.imageWidth, 240 / picture.imageHeight, 1)
            picture.drawWidth = picture.imageWidth * factor
            picture.drawHeight = picture.imageHeight * factor
            story.append(KeepTogether([picture, Spacer(1, 6), p(image["caption"], small)]))
        story += [Spacer(1, 10), Paragraph('<a href="#timeline" color="#205c4e">Back to the timeline</a>', small)]

    def page(canvas, doc):
        canvas.saveState()
        canvas.setFillColor(colors.HexColor("#fbf8ef"))
        canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, stroke=0, fill=1)
        canvas.setStrokeColor(colors.HexColor("#c6d3c5"))
        canvas.line(MARGIN, 34, PAGE_WIDTH - MARGIN, 34)
        canvas.setFont("Diary", 7)
        canvas.setFillColor(INK)
        canvas.drawString(MARGIN, 23, f"Development notebook | {raw['edition']}")
        canvas.drawRightString(PAGE_WIDTH - MARGIN, 23, str(doc.page))
        canvas.restoreState()

    doc = SimpleDocTemplate(str(target), pagesize=A5, leftMargin=MARGIN, rightMargin=MARGIN,
                            topMargin=42, bottomMargin=48, title=raw["title"], author=raw["author"],
                            subject=f"Development diary - {raw['audience']}", pageCompression=1)
    doc.build(story, onFirstPage=page, onLaterPages=page)
    return page_map


def plain_text(raw: dict, entries: list[dict]) -> str:
    lines = [raw["title"], "", raw["subtitle"], "", raw["scopeNote"]]
    for entry in entries:
        lines += ["", f"{entry['label']}: {entry['heading']}", "",
                  *[value + "\n" for value in entry["paragraphs"]]]
    return "\n".join(lines) + "\n"


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build(manuscript: Path, source_root: Path, edition_dir: Path) -> dict:
    root = source_root.resolve(strict=True)
    manuscript = manuscript.resolve(strict=True)
    content = manuscript.read_bytes()
    raw, entries, sources = validate(json.loads(content), root)
    edition_dir = edition_dir.absolute()
    if edition_dir.exists():
        raise FileExistsError(f"Edition already exists; choose a new directory: {edition_dir}")
    edition_dir.mkdir(parents=True, exist_ok=False)
    # Any later failure leaves a visibly incomplete directory; never replace an old edition.
    write_json(edition_dir / "review.json", {
        "state": "incomplete", "semanticReview": "not-recorded",
        "visualReview": "not-recorded", "humanAcceptance": "not-requested", "published": False,
    })
    (edition_dir / "manuscript.json").write_bytes(content)
    frozen = edition_dir / "sources"
    frozen.mkdir()
    receipts = []
    for sid, (path, data) in sources.items():
        name = f"{sid}{path.suffix.lower()}"
        (frozen / name).write_bytes(data)
        receipts.append({"id": sid, "declaredPath": next(s["path"] for s in raw["sources"] if s["id"] == sid),
                         "frozenPath": f"sources/{name}", "sha256": sha256(data), "bytes": len(data)})
    shutil.copyfile(Path(__file__), edition_dir / "renderer.py")
    page_map = render_pdf(raw, entries, sources, edition_dir / "journal.pdf")
    (edition_dir / "journal.txt").write_text(plain_text(raw, entries), encoding="utf-8")
    result = {
        "schemaVersion": 1, "edition": raw["edition"], "audience": raw["audience"],
        "createdAt": datetime.now(timezone.utc).isoformat(), "cutoff": raw["cutoff"],
        "manuscriptSha256": sha256(content), "rendererSha256": sha256(Path(__file__).read_bytes()),
        "reportlabVersion": reportlab.Version, "sources": receipts,
        "entryOrder": [entry["id"] for entry in entries], "pageMap": page_map,
        "pdfSha256": sha256((edition_dir / "journal.pdf").read_bytes()),
        "coverage": raw["coverage"],
        "limitations": [
            "Source coverage is an authored declaration, not proof of exhaustive history or truth.",
            "PDF/UA, tagged reading order and screen-reader conformance are not established.",
            "Immutable by no-overwrite convention, not operating-system access control.",
            "Source snapshots and metadata may be private; generation is not permission to share.",
        ],
    }
    write_json(edition_dir / "manifest.json", result)
    write_json(edition_dir / "review.json", {
        "state": "rendered-unreviewed", "pdfSha256": result["pdfSha256"],
        "semanticReview": "not-recorded", "visualReview": "not-recorded",
        "humanAcceptance": "not-requested", "published": False,
    })
    return {"editionDirectory": str(edition_dir.resolve()), "pdf": str((edition_dir / "journal.pdf").resolve()),
            "pdfSha256": result["pdfSha256"], "entries": len(entries), "state": "rendered-unreviewed"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manuscript", type=Path, required=True)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--edition-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.manuscript, args.source_root, args.edition_dir), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Journal build failed: {exc}\n")


if __name__ == "__main__":
    main()
