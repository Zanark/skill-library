# Architecture

## Four separate surfaces

1. **Live sources:** dirty checkout, ignored assets, current context and active
   application state. Preserve these while inspecting and deriving exports.
2. **Private audit workspace outside the checkout:** complete path inventory,
   per-path decisions, source-to-derivative mapping, original hashes where
   permitted, backup receipts and actual restore logs. No secret values.
3. **Reviewed publication projection:** explicit public-safe source/assets and
   continuity files. Its own approved paths, links and exact staged identity
   determine what can be published, not the live source's ignore status.
4. **Independent restore workspace:** obtained from approved remote destinations
   after publication. It cannot reach back to the original checkout, warm cache
   or chat for missing content. Do not run untrusted code merely by restoring it.

Information moves from source to reviewed derivative, and only then to an
authorized destination. A hash proves byte identity, not privacy clearance,
permission, originality, authenticity or actual application function.

## Completeness is a join, not a folder count

Join the physical inventory to Git index/worktree metadata, local-only refs and
stash state, external dependency register and recovery receipts. Deleted tracked
files and Git-only work may have no physical leaf. A junction may point at
irreplaceable material outside the root; record the boundary, do not traverse it
without separate scope. Submodule references and LFS pointers are not payloads.

Git administrative metadata is enumerated but is not a public upload candidate.
Worktree-local `.git` files may refer to a shared external common directory;
inventory that dependency without copying configuration or other worktrees.
Reflog-only/dangling work must be explicitly assessed when loss matters, never
blindly published. A whole `.git` bundle can include confidential history.

## Package boundary

`inventory.py` is a standard-library metadata enumerator. Like the existing
Folder Heatmap, it refuses root/ancestor links and does not descend into
reparse points. It intentionally does not reuse the heatmap's report model:
retirement needs every entry, explicit error/boundary rows and no top-N cap,
not aggregate chart nodes. The same no-follow invariant applies.

All content classification, redaction and recovery decisions remain agent
work supported by the ledger. There is no heuristic `safeToDelete` result.
This avoids turning filename patterns or an incomplete scanner into permission
to publish or discard data.

## Recovery fidelity

Preserve byte-exact originals where required and allowed. An authored public
handoff preserves permitted working knowledge, not removed private details.
Native session exports, application databases, media source projects and signed
artifacts may need separate handling. A new chat can follow the recorded state;
this is not proof of native session import, equivalent memory or unchanged tools.
