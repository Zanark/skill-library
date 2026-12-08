# Workflow

## 1. Scope the notebook

Follow current user instructions and local contributor rules. Record the project,
period, evidence cutoff, audience, destination and existing editions. The default
audience is private-local. No questions is not permission to invent missing facts:
record conservative assumptions and continue with available authorized evidence.

Explicitly select files. An existing `.agent-context\JOURNAL.md` is a useful
starting point, not automatic permission to export MEMORY, social messages,
inboxes, raw conversations or sibling stores. Respect archives and exclusions.
Read selected dated entries, direct requirements and supporting results. Use
repository history when relevant; do not infer missing events from filenames.

## 2. Make an evidence ledger, then tell the story

For each source section/event, record inclusion entry IDs or a reason for omission.
Retain conflicts, unavailable periods and disputed outcomes. Source coverage is
an editorial declaration, not something the renderer can prove semantically.
The source ledger lives in the manuscript and generated manifest, not an index
dump inside the PDF.

Build entries around actual turning points. Explain what was requested, what
was tried, why a choice changed when known, what failed and what was left open.
Avoid repetitive headings like Request/Implementation/Tests in every entry.
Natural prose can carry these facts. Never decorate gaps with fictional weather,
conversations, feelings, quotations, timestamps or stories about other authors.
For long periods, group genuinely related events without dropping meaningful
failures, corrections or uncertainty. Do not silently summarize away the scope.

Separate event time from recording time and later retrospective correction.
If only a date is known, use the date. If nothing reliable dates the event, use
null. Imported aware timestamps convert to one explicit display offset, not a
guessed named-zone/DST interpretation. Same-day date-only entries are unordered;
equal times are also not an inferred sequence.

## 3. Show the application changing

### A proper story, suitable for later video adaptation

Read the complete draft as a connected project story. Establish what the user
wanted and why it mattered where that reason is actually known. Let obstacles
lead to attempts, evidence change decisions, and corrections earn the eventual
payoff. Keep an unresolved ending when the project is genuinely unfinished.
Explain technical details through consequences a reader can picture.

Each dated entry is a scene in that larger arc, not a task summary. Open with
the actual change or friction, carry the reader through the decision, and leave
a concrete sense of what became possible or still did not work. Newest-first
reading needs short, honest transitions to earlier context; do not rely on the
reader remembering a paragraph they have not reached yet.

The user intends to read these journals and then create YouTube scripts from
them. Preserve vivid, source-supported moments, actual quotations where allowed,
clear causal links and honest before/after differences that can later become
video scenes. Do not automatically convert the diary to a screenplay, impose
clickbait hooks, invent dialogue/emotions or simplify away uncertainty for drama.

Use `capabilities` only for material changes: planned, implemented, verified,
accepted or withdrawn. An implemented feature need not be verified; verification
does not establish human acceptance or production rollout. Explain remaining
limitations naturally. Do not use fabricated progress percentages.
The structured capability ledger remains in the editable manuscript; the PDF
and reading companion contain the prose, not repeating status-labelled blocks.
Ensure the prose itself explains every important capability change honestly.

Include selected screenshots or diagrams if available and authorized. Give
each a meaningful caption, alt description, source and historical state/date.
Do not drive the user's active app, reload it or reconstruct an old screenshot
from current code. Mockups must say mockup. Source images must be local PNG/JPEG,
not remote URLs, unsafe SVG or hidden image tags inside prose.

## 4. Freeze and render

Write a reviewed manuscript matching [the schema](REFERENCE.md), preserving
stable entry IDs across editions. Explicit source-root is a containment boundary,
not permission to ingest everything beneath it. The renderer reads only listed
files and freezes those bytes before PDF production.

Build into a **new** edition directory. Old editions are never overwritten.
Freeze first; only then append a publication milestone to a living source
journal. Otherwise an edition may cite a moving target or itself.
Changing only the living source after a build does not change the frozen edition.

## 5. Review and hand off

Run native audit, compare narrative with selected evidence, review actual PDF
rasters and record precise scope/hash in a separate review receipt. Resolve
failures by making a new edition, not silently repairing historical output.
Keep user acceptance and public sharing unset unless they actually occurred.

Give absolute PDF, manuscript and manifest paths. Describe missing periods and
consequential caveats. Updating the reusable skill does not generate a complete
journal for every project or reload all already-open agent hosts.
