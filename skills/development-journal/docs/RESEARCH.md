# Research and design decisions

Research checked December8,2026. These are external technical references, not
copied manuscripts or evidence for any actual project's historical events.

| Source | Used for | Limitation |
|---|---|---|
| [ReportLab paragraphs](https://docs.reportlab.com/reportlab/userguide/ch6_paragraphs/) | Flowing paragraphs, widows/orphans, wrapping, escaped inline anchor syntax | Paragraph accepts XML-like markup including images; arbitrary input must be escaped rather than trusted |
| [ReportLab PDF features](https://docs.reportlab.com/reportlab/userguide/ch4_pdffeatures/) | Named destinations, internal link annotations, page fitting and metadata | Working link annotations are not proof of accessibility or universal viewer behavior |
| [W3C PDF11](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF11) | Distinguish link behavior from /Link structure in tagged PDF | This renderer does not claim tagged-PDF/PDF-UA/WCAG qualification |
| [W3C Date and Time Formats Note](https://www.w3.org/TR/NOTE-datetime) | Preserve date-only versus minute/second precision and explicit offsets | Historical W3C Note, not modern normative ISO standard; our mixed-precision group order is an explicit product rule |
| [W3C PROV overview](https://www.w3.org/TR/prov-overview/) | Separate source entities, authoring activity and derived artifacts | Working Group overview Note; manifest is lightweight provenance, not a formal PROV serialization |
| [PyMuPDF licensing](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright) | Optional native QA runtime's AGPL/commercial boundary | Verify current applicable terms before redistribution/integration |

## Why this design

**Explicit current request:** a development diary, reverse chronological,
including requests, failures and application evolution, with a clickable
timeline rather than an ordinary index. That overrides a generic chaptered,
diagram-first technical-book structure **for this artifact**. It does not
revoke the user's separate technical-book preference.
The later explicit clarification is that this must read as a proper story
because the user will read project journals and develop YouTube video scripts
from them. This calls for causal continuity and source-supported scenes, not
automatic script production, invented drama or repetitive report sections.

**Editorial input instead of automatic chat export:** a file-backed history can
contain private records, archives, contradictory recollections and missing time.
A schema cannot decide what is true. The author reads an explicit corpus, writes
the story and records coverage/uncertainty; the renderer formats it.

**ReportLab/Platypus instead of browser printing:** explicit internal PDF
destinations and native pagination without a Chromium process, remote asset
loading or inherited browser security flags. Pin the version actually tested.
Bundled fonts remove dependence on private Windows font copies; unsupported
glyphs fail. This is not a general multilingual publishing engine.

**A5 notebook, quiet typography:** warm paper, generous leading, compact
date rubrics and natural prose. A cover and timeline orient the reader; entry
return links avoid page hunting. Entry page breaks favour reading over cramming.
No fake handwriting, decorations masquerading as evidence or repetitive
corporate checklist headings.

**Frozen corpus and separate receipts:** later journal edits should not shift
an older edition's evidence. Freeze before appending a publication milestone.
Hashes prove byte identity, not privacy clearance, truthful testimony, rights,
semantic completeness, human acceptance or successful upload.

**Native + visual + semantic review:** native text/bounds and destination checks
catch missing content or broken links; actual raster review catches layout
defects; source comparison catches invented claims. None substitutes for the
others. Test-driven corrections and actual reviewed scope belong in a separate
receipt, not an unsupported "fully reviewed" badge.
