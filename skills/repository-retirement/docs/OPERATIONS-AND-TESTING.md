# Operations and testing

## Helper contract

`scripts\inventory.py` uses Python 3.10+ standard library only. Its inputs are
an existing directory and a new output file in an existing private directory
outside that root. It refuses root/ancestor symlinks and Windows reparse points,
does not follow encountered boundaries and refuses an existing output.
It never opens or hashes file contents, executes Git, accesses a network,
redacts, encrypts, publishes or deletes anything.

The report records every observed entry with relative path, kind, logical
bytes, timestamp, device/inode/link count and `unreviewed` classification.
Directories, `.git`, hidden/ignored entries and empty directories are included.
Errors have explicit operation/errno records. Boundary entries are retained
without reading link targets. Paths and file existence remain private data.
Standard output contains only counts, completion and the requested output path.

Exit codes: 0 means enumeration completed without recorded errors; 2 means
partial enumeration or invalid/unwritable input/output. Failure diagnostics
go to stderr; a partial report is still explicitly incomplete. There is no
`--delete`, `--push`, `--redact`, auto-cache classifier or readiness switch.

The scan is non-atomic and not a hostile-concurrent-filesystem security boundary.
Changes, rename races, same-user tampering and external state can invalidate it.
No-follow checks reduce accidental boundary crossing, not every possible race.
It does not enumerate Windows alternate data streams, ACLs, xattrs or payloads
behind links. Account for required metadata through the approved backup method.
Do not infer byte identity from timestamps/IDs or privacy from not reading bodies.

## Qualification

From the library root:

```powershell
python -B -m unittest discover -s .\skills\repository-retirement\tests -p "test_*.py"
.\scripts\Validate-SkillLibrary.ps1
python .\scripts\verify_portable_payload.py --build
python .\scripts\verify_portable_payload.py
git --no-pager diff --check
```

Focused synthetic tests cover hidden/ignored entries, no body reads, boundary
classification/no traversal, explicit enumeration failures, rejected linked
roots/ancestors and exclusive out-of-tree output. Fixtures never use real
credentials/private archives. File-backed symlink tests may be skipped when
the OS/account cannot create them; report that scope instead of inventing proof.
Windows reparse attributes are separately checked with a synthetic stat record.

Refresh the exact SKILL hash in `source-inventory.json` after intentional edits.
Use the existing generated portable catalogue, not a hand-maintained file list.
Verify checkout path rebasing for installation and inspect an existing personal
entry before replacing it. Do not bulk-reinstall unrelated skills.

## Execution acceptance for a real project

All of these need actual evidence; this skill's tests establish none of them:

- Every physical/Git-only/external required item is covered, with no silent
  scanner failures or unexplained ignored/nested/reparse boundaries.
- Public content, paths, metadata and newly reachable history are reviewed.
  Restricted sources were not accessed or repackaged through another route.
- Required private originals have permitted independent payload and key recovery.
  A public derivative does not count as a byte-exact backup.
- Exact authorized remote refs and retrieved payload membership/bytes match.
  LFS, submodule and release objects exist independently, where applicable.
- A cold isolated restore can read the handoff, reconstruct dependencies and
  perform the documented minimum continuation workflow without local inputs.
- Final writes/membership are reconciled; active use and shared dependencies are
  checked again before separately authorized exact cleanup.

No whole-repo deletion, actual encryption, real backup, publication or project
restore is established merely by creating/installing this skill.
