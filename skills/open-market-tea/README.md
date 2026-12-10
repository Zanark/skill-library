# Open Market Tea

Say **"open Market Tea"** or **"launch Spill the Market Tea locally with
Copilot"**. The skill opens the local reader with its Copilot-backed API,
reusing healthy services instead of restarting them.

The normative [SKILL.md](SKILL.md) contains the complete launch procedure.
The [runbook](RUNBOOK.md) explains the service/state boundary, recovery,
examples, qualification and maintenance.

## Install this entry only

From the library checkout:

```powershell
copilot skill add .\skills\open-market-tea\SKILL.md
copilot skill list --json
```

The personal entry is installed under
`%USERPROFILE%\.copilot\skills\open-market-tea\SKILL.md`.
Inspect an existing differing entry before replacement. In an already-open
Copilot CLI session, use `/skills reload`; other hosts may need their supported
catalogue refresh. Installing a file does not prove a running host has reloaded it.

The library's bulk installer also includes this instruction-only skill.
It does not include or install Market Tea, .NET, frontend dependencies,
credentials, private stories or a Copilot subscription.

Requires a prepared Windows checkout of
[Zanark/SpillTheMarketTea](https://github.com/Zanark/SpillTheMarketTea), Node/npm,
.NET10 SDK, standalone authenticated Copilot CLI and an existing reconciled
durable allowance. Use an explicit checkout path or `MARKET_TEA_ROOT` on another
machine. The default local lane is documented in the skill.

**Local is not offline inference.** Copilot uses remote account quota. Exhausted
allowances stay exhausted; prepared stories remain readable. This skill does
not prepare a fresh edition, switch to a native model or open GitHub Pages.
An existing `Limit:0` policy permits ongoing preparation without an application
call cap. The launcher preserves it; opening the app never selects/migrates that
policy or removes Copilot subscription/rate limits.
