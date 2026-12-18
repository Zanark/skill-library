---
name: animated-architecture-diagrams
description: Create or repair diagram-first architecture drawings with official cloud icons, UML-style symbols, clear trust boundaries, offline HTML and SVG, default pausable directional arrow motion, a one-screen animated walkthrough that brightens only reached elements, synchronized light/dark themes, and click-to-explain details. Use for "draw the architecture", "animate the flow", "use official Azure icons", or "make this architecture understandable to a beginner". Not live resource discovery, cloud deployment, or a request to publish.
---

# Animated Architecture Diagrams

The diagram must make the system understandable to a reader with no prior
knowledge. A newcomer must be able to point to **where it starts, what moves,
what changes it, where it ends, and what cannot cross a boundary** before
opening an explanation. The page is an architecture drawing first, not a
dashboard, directory of cards, or wall of prose. Make it striking through
purposeful pictures, recognisable roles, whitespace and coherent motion.

## Find the support files

The canonical support root is
`C:\devdesk\homedesk\skill-library\skills\animated-architecture-diagrams`.
The library installer rebases this path to the owning checkout. The installed
`SKILL.md` is an instruction entry, not a detached copy of its scripts, styles,
registry or examples. If the support checkout is unavailable, say so; do not
silently substitute a different diagram generator.

Read [README.md](README.md) for entry and execution,
[RUNBOOK.md](RUNBOOK.md) for the full authoring, layout and review workflow,
[DESIGN.md](docs/DESIGN.md) for visual and animation requirements, and
[MODEL.md](docs/MODEL.md) for the executable input contract. Inspect
[the fictional worked model](examples/reading-room.json) before authoring
the first layout.

## 1. Establish the picture and its authority

1. Establish audience, system, first scenario, source cutoff and output location.
   Read the actual design, code/config or explicitly supplied image. Separate
   deployed/verified, observed, proposed, simulated and external. A design
   request is not authority for live queries, cloud operations, uploads or
   publication. The tool does not discover infrastructure.
2. Name the entry, output, main state/data owner and risky boundary in plain
   words. Define an abbreviation where it first matters. Use a short beginner
   walkthrough first; put operational caveats, alternate paths and source
   evidence one level deeper. Split dense drawings into named sheets instead of
   shrinking text. The user can explicitly choose horizontal direction; prefer
   top-to-bottom for a simple same-track sequence.
3. Keep the system's actual roles and trust boundaries. Model requests and
   responses as different directed paths. Separate read, write, permission
   and optional dependencies using labels and line styles, not just color.
   Do not imply that crossing lines meet, a read allows a write, or joined
   findings become the same type of data.

## 2. Make roles legible before labels

- Use the **actual official product SVG** next to its name for a named cloud
  service when available and approved for the diagram. Never use a lookalike or
  another service's logo. The bundled registry pins selected first-party Azure
  V25 ZIP members; use the approved local archive, never a CDN at runtime.
  Other providers or products require their own verified source/terms and
  deliberate registry support. When no verified icon exists, use a clearly
  labeled neutral symbol rather than making up a brand.
- Draw people as actors, databases as cylinders, documents as folded artifacts,
  internal software as components, real gates as diamonds, deployment units
  as blocks, and joins as visible dots. Use a distinct symbol for each role
  before relying on the text. Do not recolor, crop, rotate or distort icons.
- Frame layers and trust boundaries. Leave an inset around blocks, a gutter
  for routing, generous inter-row spacing and a separate symbol/wire legend.
  Prefer straight aligned connectors. Leave a clearly visible straight
  lead-in to each arrowhead; do not fix a crowded landing by enlarging the
  head alone. Separate entering and exiting lanes on opposite sides if possible.
- Related same-direction branches may join **before** one destination arrow.
  Mark the actual junction, keep unrelated permission/rule wires distinct,
  and preserve the original source meanings in the explanation. If a
  crossing is unavoidable, show a gap on one line and no dot there.

## 3. Build from one source

Author a JSON model with fixed coordinates and explicit routes. Run this
skill's `scripts\render_diagrams.py` first with `--check`, then with `--out`
to a **new edition directory**. Use `--azure-icons` with the verified V25
archive only when the model uses registered Azure icons. A model without an
icon must still identify the service or logical role in words.

The renderer writes readable offline `architecture.html`, separately linked
`animated-flows.html`, editable per-sheet SVG, an overview SVG, and a delivery
receipt. The same geometry drives both static and moving arrows. Do not
hand-patch a generated page and treat it as the editable source. Retain the
reviewed model, icon provenance and exact edition hashes. Static PDF is an
optional local print edition, not a substitute for animation.

## 4. Give the overview and walkthrough different motion

**Default architecture page:** At first open, give every visible directed
relationship a quiet, continuous color highlight moving from source to
arrowhead along the actual path. This includes detailed sheets, arrows
running left or up, and the lines that feed a marked join. Keep the existing
directional head and line color visible. Preserve bends, crossing gaps and
dashed access: never draw color through a gap or use motion as the only
direction cue. Leave legend samples static. This shows **direction**, not
observed traffic, branch execution, arrival order or real latency.

Put **Pause arrow motion / Play arrow motion** in the top navigation; a reader
must be able to stop all ambient movement immediately without starting or
stopping a walkthrough. Start paused when the browser requests reduced
motion, with explicit Play available for that visit. Keep a reader's Pause
choice across reload and linked-page navigation, using the link when
`file://` storage is unavailable. The SVG export and print remain static.

**Animated Flows page:** Use a separate walkthrough for bounded, named scenarios
such as one request, one failure stop and one meaningful merge. Describe a step in plain language;
animate a packet and directional arrowhead along the actual path. Emphasize
arrival, then hold long enough to read. At a join show all inputs arriving at
one point, then one output carrying those still-distinct parts. Do not run
overview arrow motion underneath this scenario. Avoid decorative loops,
simultaneous fireworks or motion that invents semantics.
Provide play/pause, restart/replay, previous/next, speed, step narration and a
static manual mode when reduced motion is requested.

Make the walkthrough **fit on one screen by default**: the whole selected
diagram, play controls, narration, progress, and step navigation must be
visible together at the intended viewport, without vertical page scrolling
or automatic panning. Reserve space for the controls first and fit the whole
SVG into the remaining width and height without clipping or distortion.
Provide explicit **Zoom diagram / Fit diagram** for close reading, within the
diagram pane. Keep controls and readouts legible; allow normal overflow rather
than hiding anything at unusually short heights or large browser text zoom.

Start each walkthrough dim. At launch illuminate its source and moving trail,
but keep the destination dim until the packet actually arrives. A traversed
arrow and reached block stay at normal brightness across subsequent steps.
An unreached node, skipped branch or incomplete join stays dim. Manual
stepping reconstructs the reached state; restart and flow switches clear
it. Do not dim the UI controls or narration. Brightness represents the
scenario, not system health or live activity.

Both pages have a quiet light/dark toggle with **visible sun and moon icons**.
Pass the chosen theme on both navigation links, not just one storage key:
separate `file://` pages may not share storage. Frosted explanations open
only when an element is activated. Make **every component, boundary, junction
and arrow** explain itself. A component dialog includes its purpose, actual
technology and dependencies, all its supported features in the declared
scope, inputs, outputs, failure behavior, state/ownership when relevant, and
evidence or gaps. Boundary dialogs name what is inside and why. Junctions
disclose what does and does not combine; arrows name both ends and what moves.
If important detail is missing, label it unknown instead of guessing. Click
again, use Close/Escape, or click outside to dismiss. Keep the dialog inside
the viewport even over a scrollable diagram, with no background text shift.
Frost is optional material; readable solid fallback is mandatory.

## 5. Prove a newcomer can use it

Read the exact SVG and both actual browser pages offline, in both themes and at
normal presentation scale plus a narrow viewport. Check label bounds, icon
aspect, junctions, head neighborhoods (including nearby unrelated lines), and
print if requested. Geometry or one passing screenshot does not establish a
legible route. Verify default color travel on straight, bent and reverse-screen
arrows, the navbar Pause/Play, and a still legend. Check that the pause survives
a round trip without storage. Then watch a separate request, merge and stop;
verify the full viewport fit, arrival-only light-up and persistence of reached
nodes, including pause, restart and step. Test keyboard dismissal, reduced
motion and both theme links.
See the [acceptance exercises](RUNBOOK.md#acceptance).

Do a teach-back with the static overview: without the source docs, can a
first-time reader explain which path does work, which carries a permission,
and why the result may stop? Any ambiguity is a revision, not a reason to give
them more prose. Do not claim a human found it easy unless someone actually
reviewed it. Deliver absolute local artifact paths, the editable model and
the limits of verification. No acquisition of credentials, deployment, remote
rendering of private data, or publishing is authorized by this skill.
