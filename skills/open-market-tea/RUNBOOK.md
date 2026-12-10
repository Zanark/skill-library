# Opening a reader without buying a new edition

## Scope and learning route

The December10 request was a reusable way to open the localhost application
with its existing Copilot support. It was not a request to regenerate every
story, replace the local model adapter, restart the active app or deploy Pages.
This focused runbook is the technical explanation for
[the launch skill](SKILL.md); its [README](README.md) is the installation route.
No new executable, background manager or application fork is bundled.

A maintainer should be able to distinguish three results: a responding API,
a reader actually connected to it, and an available prepared Copilot narrative.
None proves the next automatically.

## Two processes, persistent editorial state

```mermaid
flowchart TD
    U[Explicit open Market Tea request] --> I[Inspect checkout, ports and saved allowance]
    I --> A[Reuse healthy API or start reviewed Copilot helper]
    A --> S[Existing archive, editorial cache and durable call budget]
    A --> W[Existing bounded preparation worker]
    W --> C[Remote authenticated Copilot within remaining allowance]
    A --> F[Reuse healthy reader or start dev:review]
    F --> V[Verify local API requests and prepared receipts]
    V --> B[Open localhost in the default browser]
```

**Figure MT-L01:** arrows show control/data dependencies, not new authorization
to spend or a guarantee of upstream availability. The library stores instructions;
the application owns services and mutable state.

The frontend at3101 cannot provide prepared local Tea merely because its HTML
loads. It needs the .NET API at5100. The API's `/health` says
`scope: api-process-only`; the story response separately reports preparation
errors and carries per-article editorial receipts. A missing feed, no ready
article or a full allowance is a distinct condition, not an excuse to generate
plausible content.

The application's helper chooses the `copilot-cli` provider, isolates its
account selectors/settings and clears inherited token overrides. Credentials
stay in the existing authentication system. Its budget file must already
exist; its saved limit must match `-MaxPreparations`. Reading `Limit`/`Calls`
does not authorize changing them. The helper also builds the API in its own
artifacts lane before launching; the reader's live `.next` is not that lane.

The helper starts the existing background preparation worker. If calls remain,
it can consume that previously authorized allowance. There is deliberately no
invented read-only helper flag. A request that prohibits spending can reuse a
healthy existing instance, but cannot start this missing worker as though it
were guaranteed cache-only. Renewing a budget requires a separate scoped decision.

### Changed application policy: zero is not a renewed allowance

The December10 application correction supports `Limit:0` for explicitly selected
ongoing Tea/ELI5 and independent stock-analysis preparation. `Calls` remains the
recorded invocation total and can exceed200; zero does not mean no expenditure.
The helper preserves a dedicated isolated session UUID and both queues share a
serialized provider slot. Account authentication, rate and subscription limits
remain external stopping conditions.

An ordinary open request may reuse that existing policy or start the missing API
with its saved `-MaxPreparations 0`. It must not pass the application's separate
`-EnableContinuousPreparation` migration flag. The application owns the explicit
migration, old-ledger backup and retained expenditure; the launcher owns none of
those spending decisions. Positive saved limits retain their original bounds.
Missing/null/fractional ledger fields remain invalid, not default zero.

The actual application rollout preserved its prior six calls while migrating
the application cap to zero, retained a complete stopped-state backup and
imported one reviewed exact-source analysis. Actual1440/390browser contexts read
the Pavan Kapoor story's Tea/ELI5 and ONGC/IOC/HAL conditional receipt against
API5100/reader3101 without modifying requests. These are application rollout
observations, not a new inference or service restart performed by this launch
skill. See application source `e00390e` and its living chapters4/8; broader
output quality and all-future-story coverage are not established.

## Resolution and side effects

An explicit checkout path wins over `MARKET_TEA_ROOT`. Only the default known
base prefers the existing swipe-reader candidate, avoiding the preserved older
main worktree. Another machine must supply an actual prepared checkout; the
skill neither clones nor fabricates one.

Successful fresh startup can build the API, write its reviewed selector-only
profile/settings, launch API/frontend children, and open a browser tab. The
application may collect RSS and spend its *remaining* allowance. Reuse starts
no replacement services. Normal app reads can update its ordinary source/archive
state; this is not a promise of zero disk writes. Saves/preferences remain in
the user's browser; qualification uses a disposable browser context.

Do not change ports to evade a conflict: the application has explicit loopback
CORS origins. A foreign listener or an old/static frontend requires a clear
ownership/configuration diagnosis, not a blanket process kill. Do not clear the
archive, editorial cache, preparation journal, budgets or save storage to
make startup appear successful.

## Worked example and changed-condition retry

Suppose the intended services are already healthy and the actual durable
budget is6/6. Inspect story readiness and a Copilot model/provider receipt,
reuse both processes and open3101. Explain that preparation is paused but
existing reviewed stories are readable. Calling the helper with its default12
would fail the identity check; increasing the file to12 would erase the intended
spending boundary.

Now change the condition: the API is absent and the same valid budget remains.
Verify5100 is unowned, pass its actual saved limit6 to the reviewed helper and
wait for health/story results before starting or reusing the reader. A full
allowance remains full after restart. If the file is absent instead, stop
Copilot startup and report setup is needed; do not infer zero historical usage.
These are source-defined branches, not claims that fresh-start recovery was
performed against the user's live state during skill creation.

### MT-L-Q1: predict the result

The homepage returns200, but its requests use a public RSS converter rather
than API5100. Is localhost Copilot support qualified?

Try answering before [the explanation](#mt-l-a1-the-origin-is-part-of-the-result).

### MT-L-Q2: diagnose the failure

5100 is occupied by a process whose checkout identity is unknown. Should the
skill terminate it or start on5102?

Try answering before [the explanation](#mt-l-a2-preserve-the-owner-boundary).

## Verification and maintenance

Definition checks use the library validator, exact source/inventory/personal
hashes and enabled personal discovery. The current CLI supports single-file
`copilot skill add` and `/skills reload`; discovery is not proof that every
already-open Agency host refreshed its catalogue.

At creation, qualification should follow the healthy-reuse branch against the
real local reader/API without generation POSTs or preparation jobs. Use a fresh
browser context to verify the API origin, actual prepared modes/receipts and
unchanged durable budget. Do not drive the user's existing browser or deliberately
break its services to test cold startup. Record the actual result separately
from the source-reviewed missing-service, conflict and missing-budget branches.

On application changes, re-read `tools\start-local-api.ps1`, `package.json`,
API route/payload code and operations chapters. Changes to ports, budgets,
provider selection, worker behavior, profile layout or receipt fields affect
this procedure. Update the three skill files and their inventory/payload hashes,
then reinstall only this entry deliberately. Do not modify another session's
context store or the application to make this instruction snapshot pass.

## Explained answers

### MT-L-A1: the origin is part of the result

No. Local HTML can still be the browser-only edition. Inspect the reader's real
API5100 request, per-article prepared content and Copilot receipt. A responding
page establishes neither the transport nor the provider.
[Return to MT-L-Q1](#mt-l-q1-predict-the-result).

### MT-L-A2: preserve the owner boundary

Neither. Occupancy does not establish ownership, and an arbitrary port need
not be an allowed frontend origin. Identify the existing process and coordinate
the narrow conflict; preserve its state.
[Return to MT-L-Q2](#mt-l-q2-diagnose-the-failure).

## Source register and edition boundary

Reviewed against public Market Tea source57a54e3 on2026-12-10:
[`tools/start-local-api.ps1`](https://github.com/Zanark/SpillTheMarketTea/blob/57a54e3/tools/start-local-api.ps1),
[`package.json`](https://github.com/Zanark/SpillTheMarketTea/blob/57a54e3/package.json),
[`Program.cs`](https://github.com/Zanark/SpillTheMarketTea/blob/57a54e3/backend/src/MarketTea.Api/Program.cs)
and book chapters4/8. This supports the described startup/state contract,
not clean-machine, native-model, real-time-data or human-acceptance claims.

This is the canonical source-only technical runbook. The separate creation
story is maintained in the library's [narrative journal](../../docs/development-journal.md);
the [development ledger](../../TODO/02_DEVELOPMENT_LEDGER.todo) retains technical evidence.
No new reviewed PDF/offline technical-book or journal edition is claimed.
