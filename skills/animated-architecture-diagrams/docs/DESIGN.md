# Design: a picture first, an explanation on demand

## 1. What should the eye notice first?

The image answers the first question and the UI recedes. A clear title tells
the reader what they can learn. A person or event starts the route, an
action changes it, and an artifact makes the outcome tangible. Layers name
ownership, trust or responsibility, not arbitrary grid columns. A subtitle
clarifies the visible thing, not the whole implementation. Use actual roles
and physical placement before relying on any color, brand, or prose legend.

The [Reading Room overview](../examples/reading-room-overview.svg) is a
separate fictional rehearsal. Follow the horizontal request track before
looking down to the calendar read. In the evidence sheet, the three input
lanes need vertical spacing to go into one eastbound bundle. Compare
[Weather Telemetry](../examples/weather-telemetry.json): a simple single
chain reads top to bottom and shows original product marks with names.

## 2. What stops a line from becoming visual noise?

The runner draws the path you supply. Do not ask a renderer to guess topology.
The model verifies cardinal midpoint ports, no path through a block, no
overlapping stems, a 56-unit final approach for a 16-unit head, and nearby
wire clearance around the arrow. A point on a wire is not a route node just
because it is on top of another point. For a nonjoin the lighter-priority
route gets an 18-unit gap (data above result above request above permission
above optional). The interactive hit path is also broken there. For a true
join the incoming paths stop at the dot, without multiple arrowheads, and
one outgoing route has the final head.

Those rules are guardrails, not a routing score. A geometrically valid path
can still be ugly, thread under a header, or have a badly placed label. Use
consistent gutters (start with 40–64 units for routing bays), label anchors
separate from the head, visibly separate exits and entrances, and margin in
every panel. Inspect actual browser font widths, not just character counts.
On mobile pan the diagram at a readable scale rather than compressing the
labels. Print uses a separate fit; check legibility in the resulting PDF.

Call the line by its meaning, not its hue. The legend maps a continuous
request, data or result wire and distinct dashed permission/optional wires
to words. Use labels for important connections and the dialog for the full
contract. Light and dark change neutral backgrounds and contrast tokens,
not the meaning of an arrow. Do not recolor a cloud badge to match a theme.

## 3. How does one animated route teach cause and effect?

The overview and walkthrough answer different questions. The overview's
slow, repeating color accent says **"this line goes that way."** It follows
the SVG path from its source to its final head, even when that is left or up
on the screen. The original wire stays underneath; the moving color is
masked by dashed ink and nonjoining gaps. Do not animate the legend. Keep
the overview usable when its navbar toggle pauses it, when reduced motion
starts it paused, and in static output. Animating two inputs at once here
does not assert that they arrived together or that a live system is running.

Think of a **step** as the idea the reader is learning and a **wave** as the
arrows that can occur together. Each wave advances a packet and trail on the
same geometry as the drawing, using the browser's path length and tangent.
It holds briefly at the end so you see which block it reaches. Phase state
is derived from the chosen step and elapsed presentation time. There is no
claim that the source application runs this way in real time.

A merge is a small synchronization gate for the lesson: visually show the
last required input arriving, pulse the now-ready dot, and move a single packet
down the outbound route in a later wave. Before arriving, the packet remains
on its source route. Partial inputs are still visible but do not pulse a
finished bundle. It is not a data-loss operation or a transfer of permissions.
Unvisited nodes and routes begin dim. The moving trail shows the part of the
line already travelled; the destination does not light when the wave merely
starts. After arrival, keep that block and route at normal brightness as
history, and use the moving trail to identify the current step. Replay and
seek recalculate that history from completed waves; no stale highlight carries
over to another flow. The narrator names the current idea and the order of
its paths without making the reader track text updates each frame.

Fit the whole scene next to its controls and narration instead of following
each packet with page scroll. The stage gives the drawing the space left
after the controls and current text; the SVG keeps its aspect ratio. A
compact numbered rail keeps every step reachable, with the title available
on the button and in narration. Zoom is explicit and confined to the diagram
pane; it is not the default or a hidden cut to a smaller part of the system.

**Predict:** if the calendar is missing but the other two routes reach the
dot, will it light as ready? **Answer:** no. Both the model validator (path
order) and the reader (arrivals) distinguish a partial approach from release.
The chosen scenario can show a missing-evidence result on a separate line.
The gate's actual freshness policy remains a documented rule, not inferred
from the elapsed milliseconds.

## 4. Why put the full explanation behind the click?

The novice does not need every implementation detail at once, but the
maintainer must be able to find it. Every semantic SVG group has a stable
identifier and keyboard focus. A node glyph, wire label, junction dot or
panel surface resolves to the same explanation as its parent group. The
dialog is non-modal: the drawing stays put, the selected shape gets an
outline, and a repeat activation or dismissal closes the panel. Keyboard
activation focuses Close; Close and Escape return focus to the trigger.
The dialog stays within the viewport, scrolls for long content, and has an
opaque fallback. Select it in both themes over busy background content.

The HTML carries the same model data as its drawings. The paired navigation
links carry the selected theme and the overview's explicit arrow-motion
choice separately. Storage is only a convenience and may not span two local
file origins. The SVG is the static portable image. A frozen print edition
cannot express the behavior of a dialog or animation; keep the two HTML
pages with the edition.

**Try a design change:** suppose a fourth line is a secure read permission.
Do not feed it into the evidence dot. Give it its own port and a dashed
label. In the diagram, explain its sender, purpose and denial outcome.
If a new data source really must join the bundle, split the layout if needed
and change the release rule, the normal animation and the missing-input
animation together.
