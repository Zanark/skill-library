# Model contract, version 1

[`examples/reading-room.json`](../examples/reading-room.json) exercises two
sheets, a normal request, a three-to-one merge and a failure stop.
[`examples/weather-telemetry.json`](../examples/weather-telemetry.json) uses
optional vetted Azure artwork. Run `--check` to validate the actual model
and text fit. The JSON is data, not a script or a production configuration.

## Objects and scope

IDs begin with a lowercase ASCII letter, then use lowercase letters, digits
or hyphens, to a maximum of 48 characters. They are unique in their collection;
node and junction IDs cannot overlap on one sheet. A route or focus cannot point
to another sheet. Choose meaning-based IDs that survive layout changes.
Unknown fields and duplicate JSON object keys fail validation. Coordinates
are integer SVG units in `[x, y]`, with `[x, y, width, height]` for boxes;
the origin is at the top left. Use even dimensions when connecting to a face
whose midpoint needs an integer coordinate.

| Object | Required keys | Optional keys |
|---|---|---|
| Model | `version: 1`, `id`, `title`, `intro`, `status`, `sheets`, `flows` | — |
| Sheet | `id`, `title`, `caption`, `canvas: [width,height]`, `panels`, `nodes`, `edges` | `junctions` |
| Panel | `id`, `box`, `title`, `purpose`, `tone`, `boundary`, `evidence` | `subtitle`, `details` |
| Node | `id`, `panel`, `box`, `shape`, `title`, `purpose`, `uses`, `features`, `owner`, `state`, `limits`, `failure`, `evidence` | `subtitle`, `status`, `icon` + `product`, `details` |
| Edge | `id`, `from`, `to`, `kind`, `points`, `label`, `meaning`, `contract`, `failure`, `evidence` | `tag: [x,y]`, `details` |
| Junction | `id`, `at: [x,y]`, `title`, `purpose`, `uses`, `ready`, `failure`, `evidence` | `details` |
| Flow | `id`, `sheet`, `title`, `intro`, `steps` | — |
| Step | `title`, `explain`, `waves` | `focus: [node-id,...]` (required if `waves` is empty) |

Panel `tone`: `source`, `runtime`, `decision`, `data`, `external`.
Node `shape`: `actor`, `component`, `artifact`, `store`, `decision`,
`deployment`, `identity`, `service`. Edge `kind`: `request`, `data`,
`result`, `permission`, `optional`. An official `icon` is a registry key,
allowed only on a `service` whose `product` exactly matches its registry.
For a neutral service, put the product/role in the `title`, with a short
optional `subtitle`. There is no arbitrary external SVG URL field.

## Supply the whole element explanation

- `purpose`: what the element does and why. Node `uses`: named technology,
  dependencies and actual mechanism; junction `uses`: what stays separate.
- `features`: 1–64 nonempty individual, scoped features, up to 700 characters
  each. Include background and user-facing behavior; no feature from a
  similarly named product without evidence. If still larger, organize
  additional inventory in `details` or split the component's sheet.
- `owner`, `state` and `limits`: who controls it, what is stored or changed
  and by whom, what authorization or guarantees are absent. `boundary` on
  a panel describes trust and what may cross it. Node `status` can override
  the model's label for verified vs. proposed parts.
- Edge `meaning`: what moves. `contract`: when and under what constraints.
  Failures and junction `ready` distinguish what can leave from what must
  stop. Direction, inputs, outputs, members and join partner names are
  derived from references on this sheet, not repeated in separate prose.
- `evidence`: concise source pointer, stable name/version or explicit
  unverifiable gap in every record. Detailed configuration, links as text,
  sequencing and caveats belong in `details`, an ordered JSON object with up
  to 24 meaningful headings. Each value is plain text (up to 1,800 characters)
  or a list of 1–64 plain-text facts (up to 700 each). HTML in a value is shown
  literally. Example:

  ```json
  "details": {
    "Input fields": ["room: local room name", "from and to: requested local times"],
    "Timing gaps": "The example does not name a retry interval or retention window."
  }
  ```

Use the model `status` to label the design honestly. Put "Unknown: no reviewed
source provides the retention interval" in the affected field if appropriate;
do not omit a field, pretend it is irrelevant, or pad a dialog with invented
values. Treat the field lengths as limits for legible interactive publishing,
not targets. The full model must be no more than one MB.

## Route, label and flow constraints

- Canvas 760–2,400 wide and 420–1,800 high. One to ten non-overlapping panels
  per sheet, each at least 210 by 190, at least 24 from the left/right/bottom
  sheet edges, and at least 94 below the top. Each panel contains a node.
  Two to 45 blocks per sheet, each at least 146 by 66, with 22 inset and
  at least 89 below the panel top. A two-line title with a subtitle needs at
  least 82 units of height. Give stores and folded artifacts visual room for
  their geometry. The minimum size is not a default template.
- Draw up to 100 routes per sheet, 2–12 orthogonal points each. Do not double
  back, overlap, enter another node, or use a bend instead of a cardinal
  midpoint port. Reserve 56 straight units before entering a node. Another
  line must not enter the last 38 units at the head within the 11-unit
  lateral clearance. Nonjoin crossings need at least 11 units from each bend
  or endpoint. `tag` is the horizontal center and text baseline for a label.
  Keep the entire label out of the header, margins and blocks. A label is
  still present in the inspector when you omit its onscreen `tag`.
- Up to 12 explicit junctions per sheet, in free space. A merge has at least
  two incoming lines of the same kind and exactly one outgoing line of that
  kind. Incoming paths end at the exact `at` coordinate. Each node and
  junction must have a connection. Intentionally unused edges can remain
  visible on the sheet; a scenario is not obliged to play every path.
- One to 12 flows, each with 1–12 steps on a single sheet. A step has up to six
  `waves`, each a list of 1–5 edge IDs that travel together. Each edge can
  appear once per flow. For an outgoing junction path, **all** its incoming
  edges must occur in earlier waves of that flow, including earlier steps.
  Two inputs from different flows do not add up to a completed join.

## Outputs and change control

`architecture.html` and `animated-flows.html` are styled, offline readers.
The same paths provide each overview arrow's optional viewing motion and the
separate scenario player; no extra animated paths are authored in the model.
The player fits the current sheet into the viewport by default and derives
brightness from launched and completed waves, not from separately authored
presentation flags. A `focus` item becomes an explicit outcome at the end of
its step; it is not evidence that a different path was traversed.
`architecture.svg` is the first sheet and `sheets\<id>.svg` holds each picture.
Static SVG has accessible title and description but no inspector or player.
`manifest.json` binds the model and each generated file to a SHA-256 and
lists the official asset identities used. It is not a signature, a full
provenance journal, a PDF or a release authorization. No default autosave,
production activity or live API calls are made. Keep an exact run/visual receipt
when handing off a new edition.
