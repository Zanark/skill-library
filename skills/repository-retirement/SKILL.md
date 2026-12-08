---
name: repository-retirement
description: Audit a project before deleting its local checkout. Account for tracked, untracked, ignored and external state; prepare reviewed public-safe context/handoff derivatives; preserve irreplaceable material through authorized destinations; verify remote bytes and an isolated restore before proposing exact cleanup. Use for repo retirement, archive before deleting, safe-to-delete audit, preserve everything needed to resume, or redact context for a public repository. Never bypass exclusions, hide decryption keys in a public repo, publish private originals, or delete the repository automatically.
---

# Repository retirement: preserve first, prove recovery, clean up last

Support root:
`C:\devdesk\homedesk\skill-library\skills\repository-retirement`.
The library installer rebases this path. Read its `README.md`,
`docs\WORKFLOW.md`, `docs\REFERENCE.md` and `docs\SECURITY.md` before execution;
read `docs\OPERATIONS-AND-TESTING.md` before a completion claim.
Missing support is a blocker, not permission to improvise destructive behavior.

## Outcome and authority

Assume the entire local checkout and this chat's native session state will
become unavailable. Preserve enough approved source, assets, decisions, pending
work and reconstruction instructions for a new authorized session to continue.
Exact private bytes and native host-session resumption are separate promises;
redaction cannot preserve information it removes. Never promise an identical
agent, memory, permission state or native resume capability.

Audit/preparation is the default. Commit, push, private backup, encryption,
release upload and cleanup each need applicable explicit authority and their
own destination/scope. Creating or invoking this skill is not blanket approval
to transmit files or delete anything. Never bypass Agency/content exclusions,
ignore rules protecting secrets, ownership boundaries or failed tool gates.
If the user is unavailable, finish safe local preparation and leave unsafe or
unauthorized actions blocked; do not ask for secrets in chat.

## Mandatory sequence

1. Establish canonical repository, remote visibility, intended branch, local
   instructions, dirty/staged work, active runtimes and allowed destinations.
   Hydrate only the designated context base. Preserve other sessions' edits.
2. Read `docs\WORKFLOW.md` and inventory **all** physical entries, including
   hidden/ignored files and Git administration metadata, without reading
   restricted content. The bundled `scripts\inventory.py` enumerates metadata
   only, does not follow links/reparse points, and writes a new private report
   **outside** the checkout. It never approves publication or deletion.
3. Join the inventory to Git's tracked/index/deleted/untracked/ignored state.
   Account separately for local branches, tags, stashes, linked worktrees,
   submodules, LFS objects, nested repositories and external dependencies.
   Unreadable/opaque items, linked targets and missing required references are
   explicit unresolved boundaries, not disposable material.
4. Create a private per-path preservation ledger using the template. Assign
   exactly one primary disposition: `public-original`, `public-derivative`,
   `private-preserve`, `rebuildable`, `discard-approved`, or `blocked`. Record
   required originals separately when a public derivative is lossy.
   Unknown defaults to blocked. Names/extensions, tracked status, a matching
   remote SHA, `.gitignore` and a zero-result regex scan are not clearance.
5. Prepare a **separate export tree**, never overwrite unique working context
   with redacted text. Review authorized content semantically and replace
   private details with explicit `[REDACTED: category]` markers or original
   public-safe explanation. Review filenames, links, screenshots, binaries,
   metadata and history too. Do not copy restricted/private bodies or publish
   token-like examples. Preserve honest gaps rather than inventing replacements.
6. Author a public-safe four-file context projection in that export tree:
   README, STATE, MEMORY and newest-first JOURNAL, plus the resume guide. Prefer
   a documented `docs\agent-context` public edition when the live
   `.agent-context` is intentionally ignored; retain an explicitly public
   `.agent-context` layout only where the target already permits it. Update
   contributor startup guidance to find the reviewed edition when private
   state is absent, without overriding ownership or creating a live base. Cover
   decisions/reasons, actual requests, failed attempts, unresolved work, evidence,
   reconstruction commands and dependency roles. Explain every material loss.
   Keep private social/inbox/raw-session/credential data out. Do not copy a
   sibling's store or overwrite the active store to force a public export.
7. Preserve every required irreplaceable original through a permitted,
   independently recoverable destination. If confidential material cannot be
   published, use only an explicitly authorized protected backup. When approved
   encryption is appropriate, use a maintained authenticated-encryption tool
   and hold the decryption secret **outside the repository and checkout**.
   A public encryption recipient is not a private identity. No custom crypto,
   disguised/split/encoded in-repo keys, password hints or skill-only obscurity.
   If policy forbids transmitting the material, encryption does not override it.
8. For authorized Git publication, review an explicit path allowlist and the
   exact staged diff/tree, use verified identity and normal guarded push,
   independently read remote refs, and verify remotely retrieved file bytes.
   Include required LFS/release/submodule objects through their approved routes.
   Never blanket stage, force-add ignored context, force-push or rewrite history
   merely to finish. A fresh export file does not erase older sensitive commits.
9. Run the isolated remote-only restore drill in `docs\WORKFLOW.md` using
   `templates\RESUME.md` and `templates\RESTORE-DRILL.md`. No original checkout,
   warm cache, deleted chat or installed support path may secretly supply data.
   Decrypt only authorized private backups, validate actual restored content,
   run the project's minimum build/test/smoke workflow, and exercise an
   evidence-backed next-step scenario. Never activate old inboxes/personas,
   permissions, credentials, hooks, schedulers or deployments automatically.
10. Reconcile a fresh final inventory and all late writes. Persist the verified
    handoff and private proof outside the checkout; verify the remote identity
    containing the final public resume files. If a final update affects recovery,
    repeat the affected restore checks. A successful old drill is not current.

## Cleanup gate and reporting

Every required item must have a verified recovery route. A rebuildable item
needs a recipe, available inputs/toolchain and a successful bounded rebuild;
private originals need a proven independent backup and key recovery. Unknown,
restricted, missing, unauthorized or failed items block whole-checkout readiness.
An owner may explicitly accept an identified loss, but report a **loss-accepted
retirement**, not complete preservation.

Use the retirement-report template to distinguish inventoried, reviewed,
prepared, published, restored, blocked and loss-accepted. Report logical bytes,
not promised physical disk savings. Findings alone authorize no deletion.
Produce exact candidate paths with reasons, recovery proof and active-use
checks; never emit or run blanket `git clean`, wildcard/recursive-root removal.
Do not delete the repository/workspace root or host session-state folder.
Any separately authorized targeted cleanup must revalidate exact paths and
stop on changes, links, active writers, shared state or missing recovery proof.

The helper is not a redactor, secret scanner, encryption engine, publisher,
restore verifier or deletion executor. The executing agent owns semantic
review and the evidence gates; unavailable prerequisites stay visibly blocked.
