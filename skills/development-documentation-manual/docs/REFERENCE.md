# Reference: routes, schemas and vocabulary

## Mode routing

**Mandatory baseline for every development project:** load and follow both
[technical-book-authoring](../../technical-book-authoring/SKILL.md) and
[development-journal](../../development-journal/SKILL.md), including on
resumption. Manual 1.4 defines ongoing maintenance, milestone edition review
and explicit missing/stale-output handling. The table routes additional work;
it does not make either companion optional.

| Request/artifact | Read manual section | Required evidence emphasis | Dedicated procedure |
|---|---|---|---|
| New workstream/planning package | 2-4 | Eight fields, stable IDs, actual dependencies | Local TODO contract |
| TODO/issue/Project tracking | 3.6 | Stable mapping, visibility, issue/body/state, Project item/status and backlink | [GitHub tracking](GITHUB-TRACKING.md) |
| Persistent sync access / Actions maintenance | 3.6 | Ignored local .env runner, Git/payload exclusion, fallback discovery, verified scopes, trusted refs, secret isolation, exact-run qualification | [GitHub tracking](GITHUB-TRACKING.md) |
| Bug/feature implementation | 4-6 | Real affected path plus focused tests | Repository build/test commands |
| Frequent substantial commits / Zanark identity | 4.5 | Coherent verified outcome, staged-diff ownership, confirmed author/committer, credential login and actual transport; separate push authority | [GitHub tracking](GITHUB-TRACKING.md#zanark-identity-for-commits-and-github-operations) |
| Use desktop app/website while an agent develops it | 4.6, 14.5 | Protected instance, actual runtime/state/resource isolation, concurrent save/rebuild/failure evidence, coordinated switch and compatible recovery | [Runtime ownership](../templates/15_RUNTIME_OWNERSHIP.md) |
| Development journal (required project baseline) | 1.4, 5, 9 | Causal newest-first story, actual requests/failures/capabilities, reviewed timeline-linked PDF | development-journal; ledger is evidence, not the finished diary |
| Architecture/engineering book (required project baseline) | 1.4, 6-9 | Grounded chapters/diagrams/algorithms, worked retries, linked quizzes/explained answers and actual reviewed editions | technical-book-authoring; existing local production pipeline |
| Research/design rationale or static-site handoff | 6, 14 | Source scope/limits, actual design consequence, preview/public/deployed identity | Project research and deployment contract |
| Beginner curriculum | 7 | Prerequisites, distinct examples, demonstrated learning | Teaching contract |
| Exhaustive source explanation | 8 | Explicit scope, full range coverage and reviewed meaning | Source-atlas tooling |
| PDF/HTML edition | 9 | Native PDF and actual layout/navigation | Edition-specific pipeline |
| GUI visual reference | 10 | Surface/theme/scroll coverage and honest fixtures | Capture/reader tools |
| Image/art selection | 10 | Bounded inspected items and persisted decisions | Strictest local view budget |
| Retrospective documentary | 11 | Frozen corpus, source IDs, omissions and historical truth | Documentary contract |
| Coding/system-design clips | 11 | Full source understanding, time maps, output ASR/motion | clipfarm-leetcode |
| Audio companion | 7, 11 | Frozen textbook identity and actual chapter ranges | Companion builder |
| Music/3D/design ports | 11 | Native source, derivation, version and review | Project production runbook |
| Offline report | 12 | Collection scope/time, partial/failure states | Authorized collector/report workflow |
| Investigation/runbook | 12 | Observations, hypotheses, roles and rollback boundary | Authorized operational workflow |
| Session resumption | 13 | Owned persisted state and freshness | context-offload/context-mesh |
| Documentation graph | 13 | Index scope, confidence and source evidence | documentation-mesh |
| Release/migration | 14 | Exact allowlist, hashes, rights and separate approvals | Existing packaging tools |
| Enrich this manual | 15 | New source-backed technique or counterexample | EVOLUTION.md |

## Status is a dimension, not one universal boolean

| Dimension | Example states |
|---|---|
| Workstream execution | NOT_STARTED, IN_PROGRESS, BLOCKED, DONE |
| Procedure definition | Draft, reviewed, complete, superseded |
| Technical result | Not run, failed, partially verified, verified |
| Environment | Synthetic fixture, local, target-qualified, unknown |
| Human decision | Not requested, pending, approved, rejected |
| Artifact lifecycle | Editable, generated preview, frozen edition, packaged |
| Remote delivery | Local only, submitted, running, completed, verified target |

Use the local vocabulary rather than retrofitting these words into an existing
parser. Do preserve the distinction between the dimensions.

## Evidence verbs

| Verb | Minimum honest meaning |
|---|---|
| Discovered | Found a path/metadata entry |
| Read | Examined the specified text/range |
| Inspected | Observed the actual item at the stated level |
| Generated | Tool produced an actual output artifact |
| Validated | Named checks ran against identified inputs/output |
| Verified | Defined outcome was supported by relevant observation |
| Approved | Authorized human explicitly accepted a specified revision |
| Published | Identified content became available at the intended remote target |

Always qualify the object and scope. "Validated" without naming the gate can
hide that only JSON parsing was checked.

## Recommended source receipt fields

`Source ID`, `project label`, `source role`, `repository-relative path`,
`reviewed range/section`, `revision or hash if needed`, `review date`,
`technique supported`, `authority class`, `privacy/rights boundary`,
`limitations`, `supersedes/superseded by`.

Private receipts may retain full local paths where appropriate. Public receipts
must not expose private paths, identifiers or source bodies unnecessarily.
No placeholder receipt constitutes review evidence.

## Minimal change-impact receipt

| Changed source | Dependent document/artifact | Required update | Evidence |
|---|---|---|---|
| An actual API symbol | Usage guide/example | Correct invocation and failure behavior | Source and focused test |
| An actual widget | GUI surface inventory | New state/theme/scroll capture | Native fixture and image review |
| A frozen chapter | Companion page map | New edition concordance | Actual rendered page ranges |

Do not copy these illustrative rows as completed work.

## Common anti-patterns

- One flat TODO checklist replacing the index/workstream/ledger distinction.
- A directory count presented as exhaustive semantic review.
- Test logs copied without source revision or actual execution.
- A source hash refreshed while its explanation remains stale.
- Decorative figures with undefined arrows or unreadable labels.
- Hundreds of screenshots with no surface coverage map.
- A "refresh" button that implies new collection but reloads old embedded data.
- A design specification described as an implemented pipeline.
- A generated draft described as a sent message.
- A frozen edition silently overwritten by a prettier later layout.
- Private architecture made "public" merely by renaming entities.
- Per-project page budgets/view limits generalized into universal mandates.
- A master procedure's DONE state reused as proof that a new run passed.
- Separate ports/worktrees mistaken for state isolation, or a running process
  mistaken for a frozen build while its assets are being overwritten.
- Tests driving the user's active profile, blanket process kills or a code
  rollback described as recovery from an incompatible data migration.
- Timer/file-count/empty commits replacing coherent working checkpoints, blanket
  staging of shared dirty work, or a PAT login mistaken for local Git attribution.

## Terms

**Canonical source:** the editable authority from which a derivative is built.
**Edition:** a specific frozen reading artifact and its source/manifest identity.
**Concordance:** mapping of stable IDs between editions, page ranges or companions.
**Coverage:** accounting for a declared set; not automatically quality.
**Qualification:** observation in the actual target environment.
**Provenance:** evidence of origin/derivation; stronger than a filename association.
**Receipt:** an attributable record of an actual input/action/output/check.
**Worktree:** a distinct checkout that may share repository history; not a new
product simply because Context Mesh registers it as another base.
