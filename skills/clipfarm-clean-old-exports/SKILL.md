---
name: clipfarm-clean-old-exports
description: Preview or explicitly apply ClipFarm's seven-day cleanup of verified old local exports and linked disposable intermediates. Report paths, reasons, ages and byte totals in the console. Never clean arbitrary .clipfarm files, source media, Studio state, or ZIP archives.
---

# Clean old ClipFarm exports

Use the checkout at `__CLIPFARM_ROOT__`. Read
`__CLIPFARM_ROOT__\skills\clipfarm-clean-old-exports\RUNBOOK.md` and
`__CLIPFARM_ROOT__\docs\LOCAL-ARCHIVE.md`.

Run the read-only preview using the checkout's existing interpreter. Report
the latest verified export, cutoff, proposed deletions and any important
holds. Never use filesystem age alone to classify an unknown folder as junk.

Apply with the preview's exact plan ID only when the user explicitly requested
deletion in this invocation (or subsequently approved that preview). A request
to inspect disk use, build this skill, or show old exports is preview-only.
Explain if the plan becomes stale or the Studio or a publisher is busy.
Do not stop processes to get around locks.

Do not broaden scope with shell deletion, remove nonmatching files, or
delete the results or data directories. Allow the CLI to enforce file identity,
delivery evidence, Studio references and the seven-day threshold. An old
result can be the only copy: identify that possibility before applying and
do not describe retention as a backup.

Keep the report in the console. State what was deleted, why, the actual
logical bytes removed, and any failures or exclusions. Do not generate HTML,
claim measured disk savings from logical sizes, or do anything in an uploader.
