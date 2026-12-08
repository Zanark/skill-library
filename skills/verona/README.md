# Verona skill copy

`SKILL.md` is a complete copy of the skill authored in
`C:\devdesk\homedesk\Verona\.github\skills\verona\SKILL.md`.
Verona remains the source of truth; refresh this copy when that skill changes.
No companion skill references or scripts are required. This folder does not
bundle the Verona application, ignored model assets or CPU/Electron environment.

## Use in another local Agency chat

Paste:

> Read `C:\devdesk\homedesk\skill-library\skills\verona\SKILL.md` completely,
> then use Verona for this chat from `C:\devdesk\homedesk\Verona`. I opt in
> to concise spoken summaries while keeping written answers. Reuse the manager.
> Use --speaker with this chat's actual readable name; if unavailable, ask once
> for an approved spoken label. Verona prefixes it in the same queued utterance.
> Never pronounce the UUID or substitute the head/model name.
> If I name a head, join that exact compatible head; otherwise offer the existing
> heads for120seconds, then create a new properly named head if unanswered.
> With no heads, create immediately. Never recreate an operator-removed head,
> bypass maintenance, replay speech or change/restart/close a peer's head
> without my explicit direction. Per-chat visual profiles are the queued option;
> creation-only replacement needs my explicit permission and retained operation ID.

The agent needs local command access and a prepared Verona checkout.
Current speech is Kokoro-only:28upstream female/male-labelled styles with
exclusive per-physical-head ownership. Microsoft speech is archived, not a
fallback. Shared clients intentionally share their head's voice. Live settings,
overrides and cache hits cannot borrow another updated head's voice.
The compact glass header shows only head/model details. Duotone vectors include
layered windows for Always on top and red trash closing the head for all chats;
X hides only controls, and the dotted grip moves head and controls together.
Native opacity input has a glass thumb/track; zoom retains centred vectors and
a clear100%reset. Its labelled Verona Manager opens only the verified existing
manager; uncertain opening is inspected, never automatically replayed.
No Windows acrylic/desktop capture is used, and running native hosts are not
refreshed by installing this skill. Coordinate any restart explicitly.
User-directed shared live mutations use the keyed idle manager lane. Each
client can save a sparse visual profile captured with its FIFO utterance;
omitted fields remain sticky/shared and the last-used appearance stays.
Explicitly authorised logical-head replacement preserves broker/clients/
waiting jobs through a startup pause, proving old-owner exit and retaining
selected voice. No replay, unknown-owner kill or durable manager-restart claim.
It reads the skill, checks dependencies and starts/reuses one manager only with
the user's opt-in. Several chats may explicitly share one warm head/FIFO;
`join --new` instead requests a separate head. Closed/retired heads require a
fresh user request, never automatic recovery or fallback creation.
No manual Verona launch is necessary. Approve only scoped required access.
Installation or reading alone does not activate narration or devices.
This explicit-path approach does not assume Agency has Copilot's commands or
that an already-open chat automatically refreshes its discovered skills.

For Copilot CLI 1.0.114, optional personal installation is:

```powershell
copilot skill add C:\devdesk\homedesk\skill-library\skills\verona\SKILL.md
copilot skill list --json
```

Inspect an existing installation before replacing it. Copilot documents
interactive `/skills reload`; this is not a verified Agency command.
