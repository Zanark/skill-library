# Examples

## Generate the independent fictional demo

From the library checkout, using a fresh skill-owned virtual environment:

```powershell
python -m venv .\skills\development-journal\.venv
.\skills\development-journal\.venv\Scripts\python.exe -m pip install -r .\skills\development-journal\requirements-qa.txt
.\skills\development-journal\.venv\Scripts\python.exe .\skills\development-journal\scripts\render_journal.py --manuscript .\skills\development-journal\examples\manuscript.json --source-root .\skills\development-journal\examples --edition-dir .\skills\development-journal\output\seedling-demo-v1
.\skills\development-journal\.venv\Scripts\python.exe .\skills\development-journal\scripts\audit_journal.py .\skills\development-journal\output\seedling-demo-v1
```

These are checkout-relative setup commands; the renderer prints full output
paths. A second build to that destination fails rather than overwriting it.
Use `seedling-demo-v2` for a later candidate.

Expected story order: the corrected save at18:20, the misleading Saved button
at10:05, the earlier date-only request, then the undated search sketch. The
fictional notes intentionally include an omitted unrelated section. No real
conversation or private context is part of the example.

## An actual project's existing journal

Request: "Make a development journal PDF from this project's JOURNAL.md."

Read only the authorized file and supporting evidence within current scope.
Write a reviewed project-local manuscript and source ledger; do not pass
JOURNAL.md straight to the JSON renderer or assume its order proves chronology.
Choose a private output directory and explicit cutoff. Preserve failures and
known gaps. If a date exists without a time, show time unknown.

## Update after another week

Keep the original edition untouched. Copy its manuscript to a new working
input, read the newly authorized evidence, add new stable IDs and distinguish
later corrections. Update cutoff/coverage and build a new edition directory.
Retain old entry IDs so readers can compare meaningful continuity. Re-run
editorial, native and actual visual review for the new PDF hash.

## Screenshots and conflicting evidence

An actual dated screenshot may illustrate what the app looked like then; an
original mockup may explain the idea but must say mockup. Register it as a
source, reference it from the entry and coverage ledger, and provide caption/alt.
Do not silently substitute a present-day screenshot for historical evidence.

If a journal says "shipped" but the only receipt is a local passing fixture,
write that conflict honestly. The later entry may correct the earlier claim;
do not upgrade the capability to accepted or rewrite old editions.
