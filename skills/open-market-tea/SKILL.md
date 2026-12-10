---
name: open-market-tea
description: Open Spill the Market Tea on localhost with its Copilot-backed .NET API and local prepared stories. Use for "open Market Tea", "open the market tea", "launch Spill the Market Tea", or "start Market Tea locally with Copilot". Reuse healthy services and preserve stories, saves and durable call budgets. Not the browser-only GitHub Pages edition or permission to renew an exhausted AI allowance.
---

# Open Market Tea

Open the actual local reader, not GitHub Pages or a frontend without its API.
This is a Windows launch procedure, not an AI provider or preparation job.
Copilot inference is remote and consumes account quota; the website is local.

## Resolve the application

Use the user's explicit checkout path, then `MARKET_TEA_ROOT` if set. Otherwise,
start from `C:\devdesk\homedesk\SpillTheMarketTea` and prefer its existing
`.local\swipe-reader-candidate` worktree, the documented local review lane.
If that candidate is absent, use the base checkout only if it contains the
current helpers and `dev:review` script. Never reset, pull, switch branches or
copy an older checkout over the running edition.

Read the selected checkout's contributor instructions, `package.json`,
`tools\start-local-api.ps1` and operations/Copilot sections in
`docs\chapters\04-operations-and-delivery.md` and
`docs\chapters\08-grounded-ai-and-native-host.md`. Missing or changed contracts
require reconciliation before launching. The separate application and its
dependencies are not installed by this skill.

## Inspect before starting

1. Check loopback listeners and their process/source ownership for API5100
   and reader3101. Verify HTTP responses, not just occupied ports.
   Never terminate an unknown listener or choose a replacement port silently.
2. Read only the `Limit` and `Calls` fields of the selected checkout's existing
   `.local\copilot-writer\home\call-budget.json`; validate integer
   `0 <= Limit <= 200` and nonnegative integer `Calls`. For positive limits,
   require `Calls <= Limit`; `Limit:0` means an already-authorized continuous
   application policy, not unused quota or zero recorded calls. Do not modify it.
   Never read, print, copy or publish credentials or full account configuration.
3. If both services are the correct healthy local edition, reuse them. Inspect
   `GET http://127.0.0.1:5100/health` and
   `GET http://127.0.0.1:5100/api/v1/stories`. Health proves only process health.
   Inspect an available article's `editorial` receipt for Copilot provider/model
   identity; source stories, preparation status and usable narratives differ.
   No story, an upstream503 or missing receipt is not proof of working AI.
4. Report `preparation.lastError`, pending/failed counts and budget exhaustion
   honestly. A full budget does not prevent reuse of prepared stories.
   It does prevent promising fresh preparation. For `Limit:0`, disclose that
   preparation can continue without an application cap; Copilot account limits
   still apply. A persistent preparation session does not remove them.

## Start only missing services

Use the host's persistent/detached background-process facility for services
that must remain available after the response. Keep each command's directory
and environment in that same process. Retain the returned process/session IDs
and logs; never start duplicate services, a watcher, scheduler or a second agent.

**API:** require the existing valid durable budget and supported signed-in
standalone Copilot CLI. From the selected checkout, run the reviewed helper
with the actual saved limit, not its default12:

```powershell
Set-Location $MarketTeaRoot
.\tools\start-local-api.ps1 -MaxPreparations $ExistingBudgetLimit
```

`$MarketTeaRoot` is the resolved checkout and `$ExistingBudgetLimit` is its
validated saved `Limit`. The helper configures `Editorial__Provider=copilot-cli`,
the existing isolated profile/cache/archive and remote Copilot adapter.
The existing preparation worker can consume the remaining authorized allowance;
starting it is not a cache-only mode. If spending is prohibited for this
invocation, do not start a missing API; report that boundary.

Never pass `-InitializeBudget`, `-CallsAlreadyUsed` or
`-EnableContinuousPreparation`, increase/migrate an allowance,
delete locks/state, create a new preparation job or reset attempts merely to
open the app. A missing budget or sign-in needs explicit setup, not a guessed
zero-spend history. Do not start `start-local-writer.ps1`, llama, Ollama or another
provider. Plain `dotnet run` does not configure this Copilot boundary.

**Reader:** after verifying the API, start the existing review command from the
same checkout. Set its API origin and clear a stale Pages base path:

```powershell
Set-Location $MarketTeaRoot
$env:NEXT_PUBLIC_API_ORIGIN = 'http://127.0.0.1:5100'
$env:NEXT_PUBLIC_BASE_PATH = ''
npm run dev:review
```

Do not install dependencies unless startup reports them missing. If restoration
is needed, protect the active instance and follow the application's locked
setup; do not mutate a shared dependency tree underneath another process.
Do not production-build into the live reader's `.next` directory.

## Verify, open and hand off

Wait with a finite deadline for both endpoints and the reader's actual page.
Check the page identifies Market Tea and, using a fresh disposable browser
context when available, that it requests API5100 rather than browser-only RSS.
Verify available Tea/ELI5/Investor content and Copilot receipts without generation
POSTs, preparation commands, mutations to the user's saves or its browser profile.
If no browser automation is available, state the narrower HTTP/source evidence.

Only after these checks, open the selected local reader in the default browser:

```powershell
Start-Process 'http://127.0.0.1:3101/'
```

If opening the OS browser fails, provide the URL and report that it was not
opened. A launched browser is not proof it rendered; HTTP/browser/AI readiness
remain separate. Say which services were reused or started and disclose paused
preparation. Keep the requested services alive. Stop only newly created owned
helpers that failed startup, never pre-existing API/frontend processes.

Do not publish/deploy, change authentication, enable paid data, fetch full article
bodies or fabricate missing stories. An explicit request to prepare a new finite
edition is separate work with its own allowance/review/publication gates.
