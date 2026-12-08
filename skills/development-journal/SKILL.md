---
name: development-journal
description: "Create or update a source-backed development diary as a polished newest-first PDF with a clickable date/time timeline. Includes actual user requests, decisions, failed and abandoned attempts, corrections, unresolved work and the application's evolving capabilities. Can use an explicitly selected .agent-context/JOURNAL.md; not a conventional technical book, raw-chat export or automatic public upload."
---

# Development Journal

Make it feel like opening someone's development notebook, not reading a status
report. The user will read the project story and use it to develop a YouTube
video script: make the causal narrative genuinely readable before considering
video adaptation. This skill produces the journal, not an automatically
published video or a sensationalized script. The canonical support root is
`C:\devdesk\homedesk\skill-library\skills\development-journal`.
The library installer rebases that path to its actual checkout. Supporting
scripts, examples and docs remain in the checkout, not beside the installed
`SKILL.md`. Missing support is a visible blocker.

## Required reads

Read `README.md`, `docs\WORKFLOW.md`, `docs\REFERENCE.md` and
`docs\OPERATIONS-AND-TESTING.md` under the support root. Use
`docs\EXAMPLES.md` for a runnable independently fictional example and
`docs\RESEARCH.md` for researched design decisions and their limits.
Follow the target project's contributor rules and existing journal conventions.
Use context-offload/context-mesh only where applicable; never create a new store
or claim ownership of a sibling merely to make this journal.

## Editorial contract

1. Establish the project, covered period, evidence cutoff, existing editions and
   explicit source allowlist. Default to private local output. Use the user's
   current scope; if questions are prohibited, make conservative documented
   assumptions instead of expanding access.
2. Read the selected sources, including relevant existing JOURNAL entries. Build
   an evidence/coverage ledger before writing: which requests, attempts,
   failures, corrections, choices and capability changes are included, omitted
   with reasons, disputed or unavailable. Include meaningful setbacks and
   unfinished work, not only successes. "Everything" means the declared corpus
   and period, never unseen chats or deleted evidence.
3. Write readable narrative entries in the voice supported by the evidence.
   Build a connected story: the original desire and stakes, obstacles, attempts,
   surprising discoveries, turning points, tradeoffs, earned payoffs and the
   remaining tension. Use only evidence-supported reasons/stakes; do not invent
   drama. Give each dated scene a clear purpose and connect it to the larger
   project so the reader need not know the codebase. Explain technical details
   through what they changed for the person using the app. Vary rhythm and
   paragraph length; avoid report-speak, repetitive summaries or a changelog
   dressed up with dramatic headings.
   First person is fine for the actual author's recorded actions, not invented
   inner thoughts, emotions, dialogue or another person's experiences. Attribute
   reported events and recollections. Preserve contemporaneous uncertainty;
   distinguish later corrections rather than pretending the earlier day knew
   the future. Quote exact user words only when available and appropriate.
4. Put newest dates first. Keep stable entry IDs. Preserve actual time precision
   and explicit timezone/offset; never manufacture midnight from a date, infer a
   date from file mtime, or put an undated event into a convenient sequence.
   Date-only events form a labelled unordered group after timed events on that
   date; undated entries come last. Equal timestamps do not imply ordering.
5. Show what the app could and could not do at each point. Distinguish planned,
   implemented, verified, accepted and withdrawn claims; no invented completion
   percentages. Weave these changes into the story; keep the structured
   capability checklist in the source manuscript, not visible report-style
   blocks in the PDF. Use approved dated screenshots/diagrams with captions when they
   materially show evolution. Label mockups as mockups; code alone is not a
   historical screenshot and a passing test is not human approval.
6. Deliver a quiet, readable PDF: cover, clickable date/time timeline, then diary
   entries with return links. No conventional TOC/index, repeated corporate
   template, empty checklist headings or forced chapters. Keep detailed source
   receipts out of the story in a separate manifest. Long entries may span pages.
7. Freeze selected inputs before rendering into a new edition directory. Never
   overwrite old editions or append the new publication milestone to a source
   before freezing it. Keep editable manuscript and source ledger; later updates
   create a new edition with new entries/corrections and a fresh cutoff.

## Local production

Use the bundled `scripts\render_journal.py`; it formats reviewed JSON and never
calls a model, crawls chats or downloads media. See the reference for schema.
Create a dedicated venv and restore `requirements.txt` before rendering.
Use `requirements-qa.txt` for native PDF checks; review its licensing note.
Do not install into another app's environment.

```powershell
python "<SUPPORT>\scripts\render_journal.py" --manuscript "<INPUT>\manuscript.json" --source-root "<ALLOWLIST-ROOT>" --edition-dir "<PROJECT>\output\journal\edition-001"
python "<SUPPORT>\scripts\audit_journal.py" "<PROJECT>\output\journal\edition-001"
```

Replace placeholders with resolved absolute paths and use the prepared venv's
Python. An installed instruction is not an installed renderer environment.
Local sources and their frozen copies can be private even when the PDF is
redacted. Do not copy private inputs into this public skill repository.

## Completion gates

- Check factual support and declared coverage, uncertainty, newest-first order,
  actual requests/failures and capability progression. A source hash identifies
  bytes, not truth, rights, privacy clearance or exhaustive history.
- Read the whole narrative as a story, not isolated entries: can a reader follow
  the project's desire, obstacles, changed decisions and earned outcome, and
  identify scenes worth adapting into a video? Keep reverse chronology clear
  with brief grounded transitions. Do not invent a cliffhanger, dialogue,
  motivation or neat ending, or replace the diary with a YouTube script.
- Run the native audit: frozen hashes, full entry text survival, native text
  bounds and exact timeline/return destinations. Inspect actual rasterized PDF
  pages/contact sheets, especially timeline, first/last and longest entries,
  page breaks, long tokens and every included figure. Expand inspection for
  large or varied editions; state the actual reviewed pages.
- Record checks, actual PDF hash, visual scope and unresolved limitations in a
  separate review receipt. Rendering, automated QA, editorial review, visual
  review, user acceptance and publication are distinct. Do not claim PDF/UA or
  screen-reader conformance; this renderer is not a qualified tagged-PDF system.
- Share full absolute PDF/manuscript/manifest paths. Preserve existing journals
  and editions. Update only owned continuity. No upload, push, email, scheduling,
  source deletion or app restart is implied by journal generation.
