# Operations and testing

## Environment and dependency scope

The renderer uses Python3.10+ and ReportLab5.1.2. The library's overall installer
has its own Windows/Python prerequisites. `requirements.txt` pins the direct
renderer dependency; it is not a full hash-locked transitive environment.
The optional native auditor/test suite uses PyMuPDF1.28.0 plus Pillow supplied
by ReportLab. Restore `requirements-qa.txt` in a dedicated venv.

ReportLab open-source packages carry BSD licensing; bundled Vera fonts retain
their own font licensing in the installed distribution. Do not copy proprietary
Windows fonts to make the skill portable. PyMuPDF is offered under AGPL or
commercial terms; review the applicable upstream terms before redistributing
or incorporating its QA runtime into another product. No Python packages or
font binaries are vendored here.

```powershell
.\skills\development-journal\.venv\Scripts\python.exe -m unittest discover -s .\skills\development-journal\tests -v
```

Focused cases cover newest-first/offset/date-only ordering, exact timeline and
return pages, text surviving long-token/multipage flow, escaped literal markup,
local images, immutable edition refusal, frozen-source independence/tampering,
invalid evidence/paths/timestamps and unsupported-font failure.

## Required review

1. Verify evidence and coverage semantically; inspect sources instead of treating
   their hashes as truth. Check quotation accuracy, authorship, omissions,
   timestamp precision, failures and capability states.
2. Run `audit_journal.py <absolute-edition-directory>`. Save its actual result in
   a separate receipt tied to the PDF hash. It checks full paragraph/caption
   survival across each entry's page range, native span bounds and exact native
   link destinations. It does not simulate a human clicking in every PDF viewer.
3. Rasterize the actual PDF using PyMuPDF and inspect a contact sheet. For the
   small demo, inspect **all pages**. For larger varied books, cover the timeline,
   first/last and longest entries, all figures and representative continuation
   pages; expand for every observed anomaly. Record exact page scope, not "looks
   good" based only on extracted text or screenshot dimensions.
4. Preserve distinct states: rendered, native-checked, editorial-reviewed,
   visually-reviewed, human-accepted and published. Tests do not set acceptance.

No PDF/UA, WCAG, universal script/font coverage or assistive-technology acceptance
is established. Caption/alt metadata and functioning links alone do not prove
tagged PDF semantics. Long unsupported Unicode fails instead of producing
invisible boxes; choose a deliberate licensed-font/shaping extension if needed.

## Failure and recovery

- Missing dependency: restore the declared manifest in the isolated environment,
  not global Python or another running application's environment.
- Invalid/escaping source or unknown evidence: fix the allowlist/manuscript.
  Do not disable validation or crawl a broader folder to find replacements.
- Existing edition: choose a new edition directory; never overwrite it.
- Font/layout/image/build failure: `review.json` remains incomplete. Inspect the
  error, correct the working input/tooling and make a new candidate. Do not
  call the leftover PDF a reviewed deliverable.
- Audit mismatch: stop sharing that candidate. Determine actual tampering or
  code/input defect; do not regenerate hashes merely to turn red into green.
- Source changed later: the edition still audits against its frozen bytes.
  Deliberately create a new edition to include the newer source.

No cleanup deletes existing sources, journals, app data or prior editions.
Generated output may be private. Do not push/upload it automatically or imply
installation reloads already-running Agency sessions.
