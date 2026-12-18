# Animated Architecture Diagrams

Draw a system a newcomer can explain back to you. Start with a readable picture
of who acts, what moves and where it stops. A slow color highlight shows the
direction on each arrow by default; **Pause arrow motion** in the header
stops that cue. Open **Animated flows** to see a separate, narrated trip.
Click an element to see its implementation and evidence. Both pages work
from disk, including the theme and arrow-pause handoff.

![Reading room diagram: a member sends a seat request through validation and comparison, then a librarian receives a review note](examples/reading-room-overview.svg)

*Fictional preview. The calendar supplies evidence; the line to the note is a
recommendation, not a write. The interactive edition also shows the three-way
evidence merge and the missing-calendar outcome.*

**Start here:** [Skill instructions](SKILL.md) · [Author and review](RUNBOOK.md)
· [Visual design and motion](docs/DESIGN.md) · [JSON model](docs/MODEL.md)

## Try it offline

From the library checkout, with Python 3.10+ and a modern browser:

```powershell
$edition = Join-Path $env:TEMP 'reading-room-edition-01'
python -B .\skills\animated-architecture-diagrams\scripts\render_diagrams.py .\skills\animated-architecture-diagrams\examples\reading-room.json --check
python -B .\skills\animated-architecture-diagrams\scripts\render_diagrams.py .\skills\animated-architecture-diagrams\examples\reading-room.json --out $edition
```

Open `architecture.html` in the printed edition directory, then follow **Animated flows**.
Choose **Watch three records join** and **When the calendar is missing**. In the
walkthrough, the full drawing, narration and controls fit together. Nothing
downstream lights up before the packet reaches it. Choose **Zoom diagram**
for close reading, then **Fit diagram** to see it all again. In the overview,
click **Request form** for the purpose, dependencies, itemized features,
inputs and outputs, owner, state, limits, failure, evidence and example payload.
Click the same element again to dismiss. Panning is intentional on narrow
screens in the architecture overview; it is optional in the walkthrough.

For official icons, see the [fictional vertical Azure telemetry model](examples/weather-telemetry.json)
and the [runbook's asset and test steps](RUNBOOK.md#official-icons). The library
does not redistribute the Azure SVG pack. The offline build reads only the
required, pinned SVGs from your reviewed local archive.

## Use it in Copilot

Try: *"Use animated-architecture-diagrams. Draw our proposed order intake as
an offline architecture and animate success, the approval gate, and an
unavailable dependency. Put evidence and unknowns in the element dialogs."*

Install **only this skill** with the [selective instruction install](../../docs/PORTABILITY.md#install-one-instruction-only-skill).
The installed instruction points to the owning checkout. The renderer does
not require npm, pip packages, a browser service, Azure credentials or a
network connection. It renders a reviewed model, not a live system inventory.
