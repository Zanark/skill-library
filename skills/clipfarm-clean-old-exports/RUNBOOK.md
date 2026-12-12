# Export retention runbook

From the ClipFarm checkout, with the existing environment:

```powershell
.\.venv\Scripts\python.exe -m clipfarm clean-old-exports
```

The preview reports the latest verified delivery and its age. It proposes
individual files only when the verified result and its last known asset
change are strictly more than seven elapsed days old. It prefers a workflow
publication timestamp; recognized custom collections and legacy local review
records can supply receipt dates and file modification times instead. The
original session request date is not a publication timestamp.

If the user requested deletion and the preview shows the intended scope,
copy its plan ID into the explicit command:

```powershell
.\.venv\Scripts\python.exe -m clipfarm clean-old-exports --apply PLAN_ID
```

`PLAN_ID` is the actual token printed by the preview, not a literal argument.
Before applying, stop active production through its normal controls if the
user authorizes that separately. The command refuses the active default
Studio and coordinates with shared ClipFarm publishers; it cannot reserve
arbitrary private producer scripts. A changed plan requires a new preview.

| Area | Eligible | Retained |
|---|---|---|
| `results` | Hash-matched final MP4s and their known cover/SRT files from recognized delivered bundles | ZIPs, archived sessions, manifests, sources, reviews, posting metadata, historical HTML and unknown files |
| `.clipfarm` | Matching verified movie intermediates such as review audio decodes and video-only streams, and byte-identical abandoned workflow JSON temporaries | The live database, project/job assets, source recordings, final copies, draft media, models, unique evidence and unknown files |

Files referenced by Studio state or checked workflow/batch inputs, Git-tracked
paths, hard links and links/junctions are protected. A final movie whose hash
doesn't agree with the receipt is retained. The command doesn't derive
deletion candidates from links in a gallery or filenames in an untrusted
manifest. It never removes entire directories.

Deletion is permanent. A ClipFarm private final may still exist, but that is
not guaranteed for custom or older results. Back up or keep anything you
still need. Historical galleries are not rewritten by cleanup; an old player
may no longer play, and a later shared-workflow gallery regeneration labels
missing exports. The ordinary shared publisher can restore missing media
when the exact approved private bundle and matching public manifest survive.

Read the console for `WOULD DELETE`, `DELETED`, `KEEP`, and the logical byte
totals. A failed operation stops and reports the files already deleted;
it does not roll back earlier unlinks. No HTML report, server, background
job, or account action is created.
