# Manuscript and artifact reference

Use [the complete fictional JSON](../examples/manuscript.json) as the runnable
schema example. Unknown object keys fail instead of disappearing silently.

## Top-level schemaVersion 1

| Field | Contract |
|---|---|
| schemaVersion | Integer 1 |
| title, subtitle, author | Nonempty plain text; no interpreted markup |
| edition | Stable lowercase ASCII ID: letter, then letters/digits/hyphens, at most80 characters |
| audience | private-local or fictional-demo; neither authorizes upload |
| displayOffset | Explicit +/-HH:MM, at most14:00; no assumed system timezone |
| cutoff | Offset-aware timestamp through which evidence is selected |
| scopeNote | Readable visible explanation of corpus, gaps and retrospective scope |
| sources | Nonempty list of explicit source objects |
| coverage | Nonempty list of included/omitted source sections |
| entries | Nonempty list of authored entry objects; input order is not trusted |

Timestamp syntax is YYYY-MM-DDTHH:MM, optional :SS and optional fractional seconds,
then Z or +/-HH:MM. Calendar validity and offset bounds are checked. Minute,
second and fraction precision are retained in display; date-only entries are
never converted to an invented instant. Future entries beyond cutoff fail;
a same-date unknown-time entry remains explicitly uncertain.

## Sources and coverage

Source: `id`, `path`, `description`. IDs are unique. Paths are explicit relative
files beneath `--source-root`, without traversal or remote schemes. Resolved
paths cannot escape through a link. Text types: .md/.txt/.json/.csv; images:
.png/.jpg/.jpeg. Environment files, .git, .venv, node_modules, secrets, social
and inbox path components are excluded. This is not a general secret detector.
Review each file **before** including it; the whole selected file is frozen.

Coverage row: `sourceId`, `locator`, `entryIds`, `note`. An empty entryIds array
means intentionally omitted with a substantive note. Included IDs must exist and
have entry evidence referencing that source. Every source must appear in coverage.
Locators are authored section/line/message identifiers, not automatically
executed queries. A validated locator does not prove that the claimed fact is true
or that all sections have been reviewed.

## Entries

Required: `id`, `when`, `heading`, `paragraphs`, `evidence`, `capabilities`.
Optional: `images`. IDs are unique and stable.

- `when`: aware timestamp, YYYY-MM-DD or null. Entries sort by display date
  descending, timed instants descending, same-day time-unknown group, then
  undated group. Stable IDs break ties solely for deterministic presentation.
- `paragraphs`: nonempty list of nonempty **plain text**, not Markdown/XML/HTML.
  Special characters are escaped before ReportLab parsing. Long words wrap.
- `evidence`: nonempty list of `{sourceId, locator}`.
- `capabilities`: array, possibly empty, of `{state, text}`. State is planned,
  implemented, verified, accepted or withdrawn. Supporting evidence belongs in
  this entry's evidence list; the author must justify the selected state.
  This is editorial metadata, not visible checklist blocks. The actual story
  must explain the material capability changes in its paragraphs.
- `images`: array of `{sourceId, caption, alt}` referencing an explicit raster
  source. Caption is visible; alt is retained in the manuscript, not a claim
  of tagged-PDF semantics. Images fit the page without stretching.

Text uses ReportLab's bundled Bitstream Vera fonts, including bold/italic.
Unsupported glyphs fail visibly; do not silently drop, replace or shrink away
content. Romanize with the user's approval/preferences or deliberately extend
the renderer with licensed fonts and appropriate script/shaping qualification.

## Edition directory

| File | Meaning |
|---|---|
| journal.pdf | Searchable A5 diary, timeline destinations and return links |
| journal.txt | Plain-text reading companion; deliberately not interpreted markup |
| manuscript.json | Exact input bytes, editable by copying to a new working input |
| sources/ | Exact selected source snapshots, including wholly omitted selected files |
| renderer.py | Renderer code snapshot used for this edition |
| manifest.json | Hashes, dependency version, page map, ordering, coverage and limitations |
| review.json | Initially rendered-unreviewed; acceptance/publication remain unset |

An edition directory is no-overwrite by convention, not OS-enforced immutable
storage or encryption. Private receipts and source files can disclose much more
than the PDF. Do not distribute the whole directory merely because one PDF was
approved. Review receipts should identify the exact PDF SHA-256, native check
result, editorial scope, visually inspected pages, limitations and separately
any actual human acceptance or publication.
