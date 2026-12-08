# Reference

## Primary dispositions

| Value | Meaning | Required proof |
|---|---|---|
| `public-original` | Original may be published as-is | Semantic/privacy/rights review, authority and independently retrieved remote bytes |
| `public-derivative` | Only a reviewed redacted/authored projection may be public | Mapping and explicit losses; preserve any required original separately |
| `private-preserve` | Required original cannot be public | Permitted independent backup, payload verification, actual authorized restore and separate key recovery when encrypted |
| `rebuildable` | Exact original is not required and generation is repeatable enough for the target | Retained inputs, pinned/available tools and recipe successfully run in the cold drill |
| `discard-approved` | Owner explicitly accepts losing this item | Actual scoped permission and stated consequence; not inferred from age, extension or task pressure |
| `blocked` | Unknown, restricted, missing, unreviewed, failed or unauthorized | No cleanup recommendation until resolved or explicit loss accepted |

Keep required-private-original recovery on its own row or linked obligation.
Marking a context derivative public never clears the raw context's obligation.
Directories are not automatically rebuildable. Empty directories, file modes,
hard links, alternate streams, extended attributes and application-specific
metadata may matter; document what the chosen backup format actually retains.

## Private ledger

Use `templates\preservation-ledger.example.json` as a starting vocabulary, not
an automatically enforced schema. Give every row a stable ID, covered paths,
role, sensitivity, irreplaceability, `originalRequired`, disposition, reason,
source observation identity, independent destination, evidence and outstanding
blockers. Store exact private filenames/hashes only where allowed.

Maintain a membership set so added/removed entries cannot disappear inside
aggregate totals. Count inaccessible boundaries explicitly. Cross-reference
external objects and Git-only items even though the helper cannot inventory
their payloads. Treat file timestamps/IDs as observations, not content hashes.

## Public resume projection

Public context files are deliberately authored derivatives. Label the
audience and export cutoff, never their private source paths or raw identifiers.
Use `[REDACTED: category]` where a genuine omission belongs; do not replace useful
causal explanation with hundreds of contextless markers. Keep stable aliases
consistent, but do not assume renaming a company/service makes private material
public-safe. Never embed a private alias map or reconstructable fragments.

Public README explains the handoff contract and entry order. STATE records
capabilities, open work, next steps and evidence limits. MEMORY holds approved
decisions/conventions. JOURNAL is newest-first causal history. Add project-local
resume instructions and prerequisites; do not import historical host grants,
execute old commands automatically or register a second persona/store.
Where the live store stays ignored, use a discoverable `docs\agent-context`
edition and contributor-entry fallback, not an ignore bypass.

## Evidence ladder

`inventoried` -> `reviewed` -> `prepared` -> `published` -> `restored`.

These are separate dimensions, not a guarantee of linear automatic promotion.
A helper report can be structurally complete with every file still unreviewed.
`enumerationComplete` means no recorded scan errors, not all external targets
were traversed. `boundaries` lists no-follow entries and special file types.

An item is recoverable only when its required approved payload/recipe and
dependencies have actually been retrieved and exercised. The final report is
`blocked`, `preserved-and-restored`, or `loss-accepted-retirement`; none of those
statuses grants deletion permission. Do not label an owner waiver full backup.

## Time, storage and confidentiality

Record observation and restore timestamps, actual source identity and tooling.
Repeat affected checks after changes; same size/time does not establish same
content. File size totals are logical bytes counted per path, not physical free
space. Hard links, compression, sparse files, deduplication and open handles
change actual reclaimable space.

Private reports can expose paths, file existence, object hashes and storage
locations. Keep them private even though they contain no file-body excerpts.
Publish a separately reviewed minimal receipt, not the complete inventory.
