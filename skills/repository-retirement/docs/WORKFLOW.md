# Workflow

## 1. Scope and private audit location

Record the resolved checkout, intended remote/branch and actual visibility,
target deletion boundary, current dirty/staged work and authorized operations.
Read local contributor rules and the current base's context. Never modify a
sibling store. Keep private receipts and backup payloads outside the checkout,
not in another folder that is also scheduled for deletion.

Identify running apps, servers, background jobs and other sessions that read or
write the project, share `.git`, load installed skill support or retain unsaved
documents. Inventory does not grant authority to stop them. Prefer a coordinated
quiescent snapshot, application-native export or supported database backup;
copying a live SQLite database without its transaction consistency is not proof
of recovery. Re-authenticate on restore instead of backing up credentials.

## 2. Inventory and account for every boundary

Run the metadata helper once into a new private report. Exit 2 means the report
has enumeration failures. Boundary rows are deliberately not traversed. A
successful scan means observed metadata enumeration only, not a coherent snapshot
or deletion readiness. Review all failures, links, reparse points, nested roots
and external references. Do not read restricted files with an alternative tool.

Use repository-standard Git tooling to inspect all of the following. Batch
bounded local metadata queries; never dump secret-bearing configuration or URLs.

```powershell
git --no-pager status --porcelain=v1 -z --untracked-files=all
git ls-files --stage -z
git ls-files --others --ignored --exclude-standard -z
git ls-files --deleted -z
git for-each-ref --format="%(refname) %(objectname)" refs/heads refs/tags refs/stash
git worktree list --porcelain
git rev-parse --git-common-dir
```

These are local evidence, not proof of current remote refs. Parse NUL records
without splitting quoted names or rename pairs on spaces. Git index modes
identify submodules/symlinks even when their working directories are absent.
Explicitly assess stashes, detached HEAD and valuable reflog-only work before
discarding the common Git directory. Reconcile branches/tags against a fresh,
authorized remote read, not stale `origin/*`.

Inventory external asset paths, model packs, generated-but-unique outputs,
databases, user-provided artwork, patches, authoring projects, private source
registries, package availability, certificates/licences and checkout-backed
installed tools. Classify dependencies without collecting credentials,
permissions or personal account data. Required inaccessible input blocks recovery.

## 3. Decide per path and dependency

Create one private ledger row for every physical entry or justified grouped
directory, plus deleted tracked/Git-only and external items. Grouping may reduce
review effort but must preserve a complete leaf membership list and exceptions.
Never dismiss a whole ignored directory because its name resembles a cache.

For each row record role, sensitivity, irreplaceability, original requirement,
disposition, publication authority, destination, verification and reconstruction
recipe. Start unknowns blocked. An already-public source still needs ownership/
licence and history review before republishing a new private derivative.

A redacted derivative and the private original are different recovery objects.
If the original matters, its private recovery must be verified even after the
derivative is public. Do not count a checksum or an unavailable archive receipt
as the missing payload. Record explicit owner-accepted losses separately.

## 4. Prepare exports and continuity

Work in a separate candidate tree. Preserve the active `.agent-context` intact.
Select only authorized source content and author public-safe README/STATE/MEMORY/
JOURNAL projections plus the resume template. Preserve the four-file shape;
prefer a documented `docs\agent-context` public edition if the live
`.agent-context` is intentionally ignored. An already authorized explicitly
public `.agent-context` layout may remain; never force-add protected live state
or remove its ignore protection to satisfy the export.

Update the target's normal contributor/bootstrap entry (for example AGENTS)
to point to this reviewed public edition when private context is absent.
Test that discovery from the actual fresh clone: saved knowledge that a new
session never finds does not meet the resume requirement. Reading a public
handoff does not designate a writable context base, restore permission grants
or activate historical personas. Do not edit sibling entry points.

Make the resume entry self-contained: desired outcome, current verified source,
capabilities, explicit user choices and rationale when known, failed approaches,
remaining tasks/issue links, commands/tool versions, data schemas, architecture
invariants, evidence dates, asset provenance and what is missing/redacted. Use
stable repo-relative references, not this machine's private absolute paths.
Do not claim new-user approval or convert uncertainty into a confident story.

Run semantic/privacy review across prose, code, historical diffs, filenames,
URLs, screenshots/OCR, PDFs, metadata, notebooks, databases and archives as
applicable. Use approved local secret scanners as defense in depth, never cloud
upload services or a regex-only clearance. Uninspectable material stays blocked.
Use original public-safe explanation where placeholders would destroy meaning.

## 5. Preserve and publish only within authority

Confidential originals stay out of public Git, even when obfuscated. Follow
SECURITY for approved independent backups/key custody. If no permitted route
exists, stop at a truthful preservation blocker. Do not solve it by stripping
the only original or putting a recoverable secret in the repo.

For authorized publication, verify identity, remote/branch and side effects
(push may trigger Actions/deployment). Review an explicit staging allowlist,
the exact diff including binary identities, and all newly reachable history.
Use normal push; no force-add/force-push/ignore bypass. Read the actual remote ref
and retrieve the selected tree independently. Verify approved file membership
and bytes, not just HEAD equality. Retrieve actual LFS assets, submodule commits,
releases or other approved artifact payloads and verify their accessibility.

Do not publish an all-refs bundle to a public remote: Git bundles retain objects
and history, omit untracked working files and do not stand in for LFS, external
assets or private state. A private permitted bundle is only one part of recovery.

## 6. Rehearse after the original is conceptually gone

Use a new empty isolated destination from the real remote. Record exact ref,
commit and restored object/file identities. If multiple branches matter, verify
each selected ref and any required non-Git artifact. Do not rely on a remote
source ZIP to contain LFS objects.

Use a fresh dependency/cache/data environment appropriate to the target, with
network or licensed prerequisites explicitly recorded. Restore approved private
backups through the user's separate key-access route, not a still-present key
inside the original checkout. Verify content/hashes/permissions as appropriate.
Check archive members for traversal, links and overwrites before extraction.

Read only the restored resume files to explain the current state and identify
the next task. Run the documented minimum build/test and an application-specific
save/reopen or smoke scenario. Do not ship, enable old webhooks, execute inboxes,
reuse old permissions, submit transactions or wake dormant agents.
Missing private knowledge or an unavailable tool must appear as an actual
failure/limit, not a success-shaped fallback. A fixture drill qualifies the
fixture, not the user's repository.

## 7. Final reconciliation and cleanup proposal

Reinventory after the last write and reconcile changed membership/bytes, staged
work, new commits/stashes and active state. A non-atomic scan cannot authorize a
later deletion. Persist final resume updates, verify their new remote identity,
and rerun affected restore checks rather than creating an infinite receipt loop.
Keep detailed private drill logs outside the source and a concise reviewed
public receipt when publication is authorized.

Report exact recoverable items, unresolved boundaries and accepted losses.
Separate public restore capability from private/exact recovery. Recommend only
exact, revalidated paths with no active use and proven recovery routes.
Do not execute whole-repo/root removal. A hosted website continuing to work
does not prove editable local state or chat history is recoverable.
