# Author, render and review an architecture edition

## 1. Decide what the reader will be able to explain

Write this sentence before laying out boxes: **"When [person or event] asks for
[thing], [system] moves or changes [thing] until [outcome], unless [stop]."**
For the reading room: a member asks for a seat; the service checks the request
against records and gives a librarian a recommendation. No seat is held.

Inventory the approved code, diagrams, decisions or configuration that support
the story. For each important statement record its basis and whether it is
verified, observed, proposed, simulated, external or unknown. Check the
configured data owner, permission scope and write path separately; a line
in a slide is not proof of an allowed operation or a working deployment.
Define the user-facing result and a failure before adding service names.

Build a reading sequence with a main overview first, followed by separate
sheets for evidence, trust, deployment or operations that actually help the
reader. Trace an ordinary run by finger before tackling a difficult one.
Label each sheet with a question or takeaway, a crisp caption, and the same
terms used in the other views. Keep a single obvious start and finish in the
overview. Order independent sources in visual lanes; prefer a simple vertical
sequence unless aligned parallel inputs or the selected reference are easier
to read side-by-side.

## 2. Make a route the eye can follow

1. Pick recognizable roles: person, software, data store, document, deployed
   unit, permission, decision. Use both text and shape; do not make someone
   learn a product logo before they can follow a picture.
2. Name each area by its role or trust owner. Keep its header separate from
   the wires. Place larger boxes and margins than the minimums in the
   [model contract](docs/MODEL.md). First fit the labels at native size, then
   author paths. Move a node instead of adding a gratuitous curve.
3. Give each route a verb or a payload. Start at the native edge of the source;
   enter the intended target face. In/out on different faces is easier to
   scan. Align straight lines whenever possible. Leave a long final shaft so
   the head reads as the end of one route, not a stray triangle.
4. Route one layer at a time: request, evidence, result, then access and optional
   dependencies. Add a visible gap at a non-joining crossing. Place a junction
   well before a destination only when items genuinely travel together. Do not
   replace independent calls or a permission with a fake bus. Put the labels
   beside the wire they name, not over a shape, a crossing gap or its arrowhead.
5. Show one layer of detail in the picture and deeper detail in the inspector.
   If a subtitle is hard to fit, shorten it and retain the real information
   behind the click. If many items compete for attention, split a sheet rather
   than shrinking the font.

| What the reader sees | What to change |
|---|---|
| An arrow turns just before its head | Align the ports or move the last bend farther upstream |
| Three arrowheads pile up next to a block | Decide whether three inputs remain independent. If they truly travel together, merge in open space and name one outbound bundle. Otherwise give them separate faces or sheets |
| One line crosses another and appears to join | Separate the lanes or mark a nonjoin gap; a real join gets a dot |
| Missing calendar is colored as approval or rejection | Show an explicit unknown or review result; stop the unsupported path |
| The overview looks like cards laid out on a website | Use frames, roles, port alignment and a single routed reading sequence; move inventory detail out of the picture |

## 3. Explain every semantic element

Click any block, boundary, arrow (including its visible label), or junction.
It must open a short answer first, with complete supporting details below.
The backdrop is not the diagram's content. No long intro, moving layout, or
modal takeover is needed just to inspect a label.

**Blocks:** cover purpose, real software/services, internal mechanism and
dependencies, all features in the declared scope, triggers and inputs,
outputs and side effects, ownership, persisted vs. transient state, what
the permission actually grants, limits, retries or stop conditions, and
evidence. Name important configuration, schemas or thresholds in focused
`details` sections instead of flattening them into one paragraph. Do not
promise every feature of a vendor product; inventory the features used by
this design. Note important omissions and unknowns by name, e.g. "The
dashboard reads one revision; retention and the retry limit are unverified."

**Boundaries, routes and joins:** explain what belongs inside and why access
changes there; name a route's source/destination, carried value, precondition,
transport or operation, and what happens if it fails. For a merge, list the
inputs, matching or release rule, missing-input result, and what stays
separate. Use exact public or intended-audience evidence references with
files/symbols and versions; plain-text references are supported. Missing
evidence is an explicit statement, not an excuse to borrow facts. Never add
credentials, identifiers that are not approved for the audience, or private
implementation paths to a public example.

## 4. Animate the evidence, not the decor

The overview starts with a slow color highlight following each directed path.
Keep the original stroke and arrowhead visible, and keep dashed permissions
and nonjoining gaps intact. Leave legend samples still. The top navigation's
**Pause arrow motion / Play arrow motion** affects only the overview, not the
scenario controls. Respect reduced motion on first open. A reader who pauses
should not get motion back merely by reloading or following the walkthrough
link and returning, even with browser storage blocked.

Name scenarios for what the reader is trying to learn. Narrate **trigger →
change → result** in short steps. A wave moves the current edges concurrently;
the next wave follows arrival. For a real join, require all incoming edges
before the single outgoing edge. When a branch is absent, do not invent a
bundle or animate the successful result; use a different proven route or a
focus-only stop. Explain the changed condition and ask readers to predict the
outcome before playing it.

The renderer maps packets and highlighted trails to the actual drawn SVG
paths. It does not infer a runtime schedule or assert real latency. Playback
begins on **Play**, pauses on inspection or tab hide, and has Previous, Next,
direct step selection, speed and Restart. Restart resets to step one while
paused; a completed playback can be replayed. Reduced-motion mode retains
the same narration and completed highlights, without moving packets.

Keep the current pathway, playback controls, step rail and narration in one
viewport. Use a short title, compact numbered steps with full accessible
names, and a flexible diagram pane that fits the full SVG in both dimensions.
Do not grow the document or pan as the active edge or paragraph changes in
normal playback. If a reader wants full-size glyphs, **Zoom diagram** lets
them pan that pane; **Fit diagram** restores the whole view. On tiny viewports
or large text zoom, natural overflow is preferable to clipped controls.

Before any step, dim components and connections without removing them. The
source and moving trail introduce the current activity. At arrival, restore
normal brightness for the destination and fully travelled route, and keep
them bright as history. An incomplete join does not gain a ready highlight.
For a stop with no moving edge, emphasize only the authored stopped outcome.
Switching scenarios must not inherit highlights, and stepping back must not
keep nodes that were only reached later.

## Official icons

For Azure use the [Azure Architecture Center icon terms](https://learn.microsoft.com/en-us/azure/architecture/icons/)
and [Well-Architected diagram guidance](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/design-diagrams).
Download the exact V25 archive linked in [the registry](assets/azure-v25.json)
to a local reviewed path. Read the current terms for the intended distribution.
Microsoft's diagram-use permission is not a blanket grant to repackage the
icon archive or use an Azure icon as your logo. The renderer reads required
ZIP members without extracting the archive, verifies their exact SHA-256,
and embeds unchanged SVG bytes with an aspect-preserving placement. Product
names appear next to the badge. Never add a shadow, mask, or color transform
to an official asset. The neutral logo backing in dark mode is outside the icon.

```powershell
$skill = Join-Path (Get-Location) 'skills\animated-architecture-diagrams'
$archive = 'C:\reviewed-assets\Azure_Public_Service_Icons_V25.zip'
$edition = Join-Path $env:TEMP 'weather-edition-01'
python -B (Join-Path $skill 'scripts\render_diagrams.py') (Join-Path $skill 'examples\weather-telemetry.json') --azure-icons $archive --check
python -B (Join-Path $skill 'scripts\render_diagrams.py') (Join-Path $skill 'examples\weather-telemetry.json') --azure-icons $archive --out $edition
```

The weather scenario's storage relationship follows
[Microsoft Learn's Application Insights resource guide](https://learn.microsoft.com/en-us/azure/azure-monitor/app/create-workspace-resource);
its site, ownership and event are invented. The registry does not cover every
Azure service or other clouds. For an unsupported product or provider, use a
truthfully named neutral role, or explicitly extend the registry and renderer
with reviewed first-party assets, scope and exact byte checks. Do not tell the
reader the neutral shape is official or use the nearest-looking badge.

## 5. Produce and preserve an edition

Keep the reviewed model editable. Run `--check` first: invalid inputs, route
crowding, missing explanations, or missing/mismatched pinned icons are errors.
Then run with `--out` instead into a **new** edition whose parent exists. Do
not overwrite earlier files. Open the two pages offline (the static drawing
can also be read with JS disabled) and check the paths in `manifest.json`.
Record the model, allowed source cutoff, asset receipts, exact review scope
and known gaps. A receipt proves which bytes were emitted, not factual truth
or human acceptance. If a render was interrupted before the receipt, do not
deliver that incomplete directory; use a new reviewed edition.

PDF, when requested: print **architecture.html** to a new local PDF (A3
landscape, background graphics, no browser headers or footers). Inspect actual
text, contrast, diagram boundaries and page breaks in the PDF instead of
trusting HTML print preview. Standard SVG and PDF do not retain animated
transport or popups; a PDF of the architecture is a static companion, not
an accessible substitute for walking the HTML. Deliver the HTML when the
motion and detail interaction are required.

## Acceptance

| Review pass | What evidence counts |
|---|---|
| Newcomer check | In the **static** picture, point to the request, inputs, action, result and trust boundary. Explain which path authorizes a read and which path carries a measurement. If the reader needs every tooltip first, revise. A real person doing this is separate evidence from the author's review. |
| Layout and visual check | Look at the actual diagram at a normal desktop width, zoomed out, narrow/keyboard panned, light and dark. Inspect title and caption fit, safe margins, head size and shaft, icons, joins, crossings and both ends of each arrow. Check that long explanations scroll without obscuring their close control. |
| Default arrow motion | On the overview, compare real time samples on straight, bent, up/left and dashed/gapped routes. Color should move toward the same head without obscuring line semantics. Pause in the navbar, then resume; verify the legend and static print are still, and the scenario player has no ambient motion. |
| Walkthrough framing and attention | At target laptop and phone sizes, measure full drawing, controls and active narration inside the same viewport. Follow actual transport samples: destination dim mid-flight, normal on arrival, still normal later; skipped branch remains dim. Verify selecting a scenario, stepping back, restarting and Zoom/Fit. |
| Interaction and motion | Check each element has a nonempty dialog and a relevant evidence section. Test repeat click, outside click, Close, Escape, Tab, Enter/Space and returning focus. Compare first/mid/arrival frames, the all-inputs-before-output order, cancellation, pause/speed/restart/step, and a missing input. With reduced motion or JS unavailable, the normal static picture stays legible. |
| Same theme and offline | On actual `file://` pages with storage disabled, switch to dark and pause arrow motion. Follow both links and reload; the overview is still paused. Switch to light and resume. Reopen offline; confirm no required remote calls, icon fetching, missing text or unsupported storage errors. |
| Output and scope | Check hashes, editable original, browser render, native PDF if requested, and honest source/status labels. Keep visual QA, factual verification, human acceptance and authority to publish distinct. |

From the library root, `python -B -m unittest discover -s tests -p "test_animated_architecture*.py"`
runs the focused checks. Browser checks use Playwright and Edge if already
available. They exercise the real offline fixtures and can be verified
separately from author/user visual review.

**Teach-back key for Reading Room.** The member initiates a request; the form
checks fields; the service reads records; the librarian reads a note. On the
evidence sheet three data inputs flow into one visible dot and leave as one
bundle. The dashed staff-role line authorizes a read through a separate port.
If the calendar is unavailable, the output bundle never launches; the gate
reports the gap and a person must review. None of these parts books a seat.
