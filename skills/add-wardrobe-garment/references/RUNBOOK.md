# Integration runbook

Read this alongside the skill, not instead of current source. This map was
refreshed against the21 December smooth-navy integration candidate, including the current score-row
dispatch, grouped catalogue and photographic templates. The former
`a1bf7c63080ecbd79f8e7e8c99fbf9495815b7f5` map is historical, not current evidence.
Recheck the actual source before every integration; these are extension traps,
not permanent enum values, counts or a garment-completion receipt.

## Executable iteration lane

From the verified website checkout, use
`npm run onboarding:check -- --garment <stable-id>` while integrating or
correcting an item. The runner owns a strict-port disposable compiled preview:
build/domain -> missing-raster/blocked-storage check -> inventory-sensitive and
exact-ID browser journeys. It fails on missing target coverage, skipped/
retried/incomplete browser results or changing qualification inputs. Per-run
JSON and timing receipts remain private; an earlier failure is not overwritten.
Add focused cases with titles beginning `<stable-id> onboarding `; their
assertions must reflect the actual construction and legal set, not blindly
reuse the current oversized tee's40/45 counts.

Repeat `--garment` for a batch: `--garment black-henley --garment maroon-henley
--garment green-henley --garment white-henley`. One build/domain sequence and
two scoped `npm run test:e2e -- --grep ...` stages cover all requested IDs.
Each ID needs its own actually passed `<stable-id> onboarding ` case.

The owner's corrected routine boundary is validated local integration, then
authorized commit/push and an exact-source deployment trigger. Public-site
verification is separate follow-up. Unrelated wallpaper optical/native checks
and an unfiltered suite do not block adding a garment. Preserve their existing
assertions and all failed/stopped evidence. Optional `--full` appends one
unfiltered fail-fast browser audit; it is not mandatory release qualification.
Agent visual review is not human acceptance; local success is not public
delivery. See `scripts\check-garment-onboarding.mjs`.

## Current production gate

The20 December template contract supersedes this historical map's
unconditional per-combination artwork requirement. Complete inventory,
ordered combination/template/product-reference coverage and review routes
first. New AI outfit editorials need a readable, durably saved personal
combination rating of3/5 or higher, a fresh check and separate production
authority. Unrated/low-rated/visit-only/unavailable combinations remain
reviewable without new art; old editorials remain unchanged. Garment-only
product photographs are not subject to this outfit gate.
Exact existing editorials replace templates in quick looks, including below3/5.
Do not show both as competing primary previews or silently replace failed
editorials with templates; preserve visible errors and product references.
Templates are photographic style/hem bases, not drawn mannequins. Reuse
approved historical photographs and masks; preserve all unmasked pixels.
All outfits grid cards stay garment-only; enlarge and match preview/reference
frames in the opened detail. See `photoTemplateFor` and its registered sources.
See `docs/OUTFIT-COLOUR-TEMPLATES.md`, `outfitCatalogue`,
`outfit-template.ts` and main's `imageGenerationPolicy`.

## Inventory and identity

| Source | Required inspection/change |
|---|---|
| `src\wardrobe.ts` / `Garment`, `wardrobe` | Stable kebab-case ID, ownership, precise descriptive name, category, approximate hex/family, detail, unknown-or-confirmed size, model, observed texture/neckline. Check existing IDs, historical garments and reference identity before inserting. |
| `validOutfit`, `outfitMode`, `outfitOuter`, `outfitGarmentIds` | Legal pieces, exact outer identity, category validation, layer order, styling restrictions and ownership. Current owned outers have explicit mappings, not arbitrary colour lookup. |
| `outfitTuck`, `outfitKey`, `outfitImage`, `outfitLabel` | Long tops default tucked; owned shorts default untucked. Explicit alternate hems have separate private keys. Editorial filenames always resolve the actual hem. Obtain names/keys from helpers; do not hand-build a different convention. |
| `outfitCombinations`, `ownedCombinations` | Supported catalogue versus standalone owned top/bottom cross-product. Audit emitted references and aliases when adding a long top; the legacy loops also enumerate historical outer colours. Preserve all old identities while adding only intentional new ones. |
| `outfitCoverImage`, `outfitEditorialTitle`, `hasOutfitArtwork` | Actual clean/cover mapping, unique title and truthful availability. Adding a title must not advertise nonexistent assets. |

Today `Category` is top/bottom, model is long-sleeve/short-sleeve/jeans/cargo,
and texture/neckline/family are finite unions. A new colour may fit an existing
family for filtering, but that does not make its exact outfit review identical.
A new kind of bottom, jacket or other category needs a coherent extension of
selection, rendering, identity, packing and validators. Record its scope and
complete those consumers; do not insert an invalid type or fake an existing one.

The owned white half sleeve uses outer token `cloud-white`; historical
`white` is not that garment. Olive uses `light-olive`; historical `olive` is a
different reference. Current olive layers restrict the inner to `white-tee`;
white layers restrict it to `lilac-tee` with jeans-type bottoms. Keep these
restrictions unless the requested new support deliberately changes them.
Never reuse a colour token to overwrite another physical garment's identity.
If another owned outer cannot fit the old colour-based representation,
introduce explicit identity support with backward decoding and old-key
regressions instead of silently aliasing it.

The smooth navy item uses `navy-half-sleeve`, family `navy` and owned outer
token `navy-blue`; its absent `texture` represents smooth fabric. Both
`warm-sand` and `navy-blue` permit all owned long-sleeve inners but neither
belongs in historical reference loops or `HistoricalColor`. Extend the
finite `GalleryOuter` selector, initial/restored gallery state, button guard,
outer mapping and score palette labels together. Every selected skater
inner must survive switching to either unrestricted outer.

The owner subsequently corrects this item's visible colour to **dusky
blue**. Keep the saved IDs and internal family stable while updating its
visible name, both swatches, product derivatives, revisioned references and
affected assessment edition. Original bright-blue bases are construction
references, not reviewed output: inspect actual `renderOutfitTemplates`
canvases for both hems, both trouser types and crew/Henley skater routes.
Check the garment's rendered chroma as well as exact preservation of
unmasked pixels. Retain the generated product master and attribute any
local colour-only derivative honestly.

Do not equate smooth with size L: only the five original smooth long sleeves
are confirmed L. The smooth navy short sleeve remains unknown size. Audit
copy and tests for assumptions such as "every half sleeve is waffle",
"choose waffle colour" or `!texture => L`; none is a valid future invariant.

## Coverage is a join, not an inventory count

Record a baseline of owned IDs, supported exact keys, art paths, assessed keys,
recommendation eligibility and existing private-data fixtures. Derive counts
again after implementation; do not paste a previous edition's totals.

1. Enumerate the new item with every relevant owned partner. For a top this
   includes all current bottoms; for a bottom, all current tops.
2. Expand legal tucked/untucked variants and compatible owned layers containing
   the item. Derive layer restrictions from implementation and the requested
   product support, not imagined universal fashion rules.
3. Give every candidate a disposition and reason. Distinguish impossible or
   explicitly out-of-scope composition from an aesthetically held but valid one.
   Do not confuse an authored fashion score with the personal image-production
   gate; record intentional image ineligibility, not a fabricated blocker.
4. Join each supported exact key to its garment IDs, image identity, unique
   title, template, reviewed assessment and actual UI route. Join clean/cover
   assets only where existing or eligible and production-authorized.
   Add recommendation status independently. Test set differences for missing
   and unexpected rows, not just equal total counts.
5. Check every new row contains the new garment, every referenced owned ID
   exists, no wrong hem/outer shares its key, and old row identities/points
   remain unchanged. Intentional aliases may share art only when they really
   depict the same composition and retain distinct historical semantics.

Do not expand all historical/unowned studies for a new garment merely to keep
an old loop uniform. Conversely, do not claim new-item coverage complete while
its valid owned combinations with previously pending trouser colours remain
unreviewed. Their new rows need exact new work; unrelated old pending rows
must not be promoted by a global switch.

## Assessment and recommendation traps

| Source | What must remain independent |
|---|---|
| `.github\skills\fashion-scoring\SKILL.md` | Evidence-led rubric and reviewed component reasoning; invoke/read before authoring points. |
| `src\fashion-score-data.ts` | Five integer components within 30/20/20/15/15, note, edition/evidence/source record. Do not overwrite old component points while appending new work. |
| `src\fashion-score.ts` / `fashionReview`, `scoreBadge`, `scoreBreakdown` | Exact review lookup, pending/error behavior and owned/reference provenance, including all new hems and layers. |
| `src\wardrobe.ts` / `pairings`, `describeOutfit`, `recommendations`, `randomRecommendation` | Authored eligibility, mood, reason and small recommendation rank. This rank is not the 100-point fashion assessment. |
| `src\life.ts` / `todayPickCandidates`, packing | Daily-pick eligibility differs from the original curated standalone recommendation list. Trace both before claiming the item is recommended everywhere. |

In the current implementation, Today additionally requires an existing exact
editorial; a five-star navy row without art still is not a Today candidate.
Inventory/rating insights, rotation and the automatic small wardrobe can
include its supported compositions without art. Preserve those distinctions
and test them explicitly rather than weakening a gate to satisfy a guessed
test. Measure the legacy exhaustive `buildCapsule` separately; the automatic
small-wardrobe helper is not the same search.

Product request URLs must include the same `editorialRevision()` as the UI,
not only an unversioned path. Verify all exported product references against
their actual outlined bytes, including old garments; a type-safe card and a
correct repository path do not establish cache-correct download URLs.

For private candidate preparation, `render-garment-outlines.py --source
<staging-transparent-directory> --output <staging-outline-directory>` can
process a staged manifest without rewriting the existing reviewed catalogue.
The default source remains the public transparent manifest. Compare all old
product bytes before promotion and retain the new source/output hash chain.

**Current score dispatch:** `fashionReview()` uses `currentReviewRows` and
`reviewBottomOrder`, covering all five owned bottoms. Row keys are
`owned-short:<family>:<hem>`, `long:<family>:<hem>`,
`layered:<inner-family>:<outer-token>` and `reference-short:<token>`.
Missing/invalid tuples throw; there is no current final-charcoal fallback.
Author new exact rows and explanations, and preserve all old tuples. Sharing a
colour family does not establish equivalent cloth, neckline or silhouette.

**Historical tables versus current rows:** the older `Pair`, `shortReviews`
and related v8 records remain audit history, not active dispatch. Keep
`HistoricalColor` exclusions consistent when adding an owned-only outer token
so it does not become another unowned reference study.

**Two-trouser curation gate:** `reviewedTrouser()` still recognizes black
cargos and blue jeans for the separate curated recommendation edit. That does
not mean other current bottoms lack authored fashion assessments. Their
missing dedicated images, selectable support and recommendation eligibility
are separate conditions. Never unlock a curation branch just to add a score,
borrow black/denim art, or describe an assessed row as unassessed.

Recommendation decisions require an actual rationale and evidence. A valid,
pictured, assessed outfit may remain held; it is not automatically a top pick.
An owner dislike guides the authored edit without creating fake private stars.

## Collection, styles and tools

| Source | Required route |
|---|---|
| `src\garment-art.ts` / `garmentImageName` | Resolve owned items to reviewed realistic garment-only WebPs under `editorial/garments`; historical references keep their old identity. No vector renderer or drawn fallback. |
| `src\editorial-assets.ts` | Public path and cache revision resolution. Owned cards resolve `garments/outlined/<id>`; register that actual asset's hash prefix without changing old revisions. |
| `src\fashion.ts` | `trouserKind`, `trouserColours`, `halfSleeveColours`, `shirtsFor`, `fashionDirections`, `fashionOutfit`; new colours stay inside existing family/type variants. |
| `src\main.ts` | `garmentPhoto`, Collection filters/search/selection, style controls, hard-coded outer labels/buttons, current preview, facts/about copy and image failure UI. |
| `src\collection-builder.ts` | `selectedGarments`, `ownedPieces`, whole-set `matchCollection`, exact-hem export via `combinationRequest`. |
| `src\tools.ts` | Automatic tools, optional legacy planner/diary/laundry/packing selectors, restricted-layer sanitization, photo overrides and tool images. Do not require logging or questionnaires. |
| `src\outfit-catalogue.ts`, `outfit-image-coverage.ts` | One ordered garment set per combination; separate hem variants, complete prospective catalogue versus legal outfits, exact ratings/aliases and truthful photo/file counts. |
| `src\outfit-boards.ts`, `outfit-template.ts` | Reusable product boards; exact existing editorial priority;16 style/hem/trouser photographic bases, bounded cache, masked linear-light recolouring and unchanged outside-mask pixels. A new colour normally reuses a base. |
| `src\outfit-compare.ts`, `preferences-export.ts` | Complete combination choices, full-view photographic comparison, exact assessments, product URLs and coverage in the separate preference export. |

Inspect actual photographic fabric, construction and framing, not just file
extensions or successful decoding. Current owned waffle half sleeves have
crossed stitching below a crew collar, not a V-neck opening; a future waffle
shirt need not. Do not fabricate a chest pocket, embroidery, cargo pocket or
Henley placket. No humans, hands or visible mannequins in owned garment cards.

`combinationRequest()` exports the public path selected by `garmentImageName()`.
Verify each exported reference exists and decodes as the intended product image.
The20December edge correction adds a smoothed white silhouette, not a frame
border. `scripts/render-garment-outlines.py` creates lossless600x800 derivatives
from hash-verified transparent originals. Review all products against both dark
and light backgrounds; preserve fabric detail, framing and original assets.
Keep `outlined/manifest.json` source/output hashes and exact revision routing
consistent across Collection, pieces, boards, tools and both exports. Private
photo overrides bypass the generated edition. A new garment needs opaque,
transparent and outlined records; never hand-copy the old garment's revision.
No numerical remaining image-view quota is exposed: try actual tools, use
contact sheets and record real failures, not an assumed allowance reset.
A correct-looking Collection card alone does not qualify downloaded URLs.
Maintain `public\editorial\garments\manifest.json`, source/crop/output hashes,
600x800 opaque framing and per-asset revisions. A flat SVG or cropped human
torso is not an acceptable replacement when generation fails; surface failure.
Also maintain `public\editorial\garments\transparent\manifest.json`, its
opaque-source binding and transparent output hash. Existing reviewed source
art does not certify a newly recoloured product. Preserve old source/output
bytes and receipts; label a derivative's actual method and unresolved review.

Keep overview styles distinct: crew full sleeves (including ribbed), Henley,
Skater layering and oversized half sleeves. Use actual current identifiers,
not the older exporter labels as user-facing style names. A genuinely new
style may warrant a family only with rationale, not because trousers changed
colour. Proposed thick everyday cargo joggers remain unowned until confirmed.

## Private compatibility and bounded computation

- `src\storage.ts`: existing localStorage preference version/key, current
  selection, saved identities and visible write failures.
- `src\life.ts`: derived garment/key sets, old backup normalization, private
  ratings, photo/laundry limits, diary/calendar, Today history, capsules and
  `validateLife()`. Keep old records decodable without manufacturing new ones.
- `src\personal-ratings.ts`: owned/reference labels, exact-key report/export.
- `src\private-store.ts`: IndexedDB transactional revision conflict and quota
  errors; do not bypass it with success-shaped local fallbacks.
- `src\preferences-export.ts`: inventory and full choice/assessment/export
  scope. Pending exact identities must export honestly without throwing.

Test old saved/reference/withdrawn-ownership data as well as a new item saved,
rated, planned, laundered and exported/restored in disposable storage. Do not
use or export the owner's actual private state as a fixture.

`buildCapsule()` currently enumerates subsets using `1 << wardrobe.length`
and flow searches. Its cost grows exponentially and JavaScript bit shifts
also have a 32-bit boundary. Re-evaluate the *actual* expanded inventory and
measure the packing path; do not merely raise a count assertion until a
timeout or overflow appears. If the requested growth exceeds usable bounds,
fix the directly affected algorithm with clear semantics and focused tests.
Do not invent a successful empty packing list or silently drop garments.

## Paired-art pipeline and evidence

The19December image-quality correction supersedes the older sheet-export
default for new outfit art. Use one native photograph per outfit, at least
1000px wide at3:4; do not make a larger file from a small panel and call it HD.
Retain the full-resolution clean/cover pair through `editorial-quality.json`
and the shared `editorialPath`/`editorialRevision` resolver, including both
coverage exports. The supplied-example renderer has deliberately fixed title/
layout; it is not an unreviewed generic57-outfit batch publisher. Historical
sheet files and receipts below remain unchanged. See
`docs/EDITORIAL-IMAGE-QUALITY.md` and workstream55 for scope and qualification.

Read `docs\EDITORIAL-COVERS.md` as dated production history, plus
`docs\CURRENT-RELEASE.md` for later qualification. Old "checks paused" prose
is not a current instruction to skip validation.

Current source/export contracts:

- `scripts\render-editorial-covers.py`: current paired exporter.
- `scripts\render-editorial-scenes.py`: older room exporter and imported
  `BATCHES`; its old equal-grid crop is not the current reviewed crop method.
- `public\editorial\combinations\sources\editorial-covers.json`: current pairs.
- `...\editorial-panel-layouts.json`: per-source/edition reviewed rectangles.
- `...\editorial-casting.webp`: four distinct fictional family references.
- `src\editorial-cover-catalogue.json`: clean illustration identity to title.
- `src\editorial-image-revisions.json`: actual output SHA256 prefixes.
- `public\editorial\combinations\editorial\` and `...\covers\`: output editions.

The current exporter is **not generic garment ingestion**. Its batch lists,
two original bottoms, extra white batches, filename-derived casting, one
white garment-thumbnail special case, and scope denominators are hard-coded.
Extend the affected batch/identity/cast/layout contract before running it for
a new garment. Do not add a batch alias that overwrites somebody else's
reviewed output. Use explicit family casting for new names.

After implementing that support and recording source-specific rectangles,
the existing command shape is:

```powershell
python scripts\render-editorial-covers.py --batch <registered-batch> --clean "<reviewed-clean-sheet>" --cover "<reviewed-cover-sheet>" --titles "<one title per registered cell>"
```

`<...>` denotes a value to replace, not a runnable batch. The current CLI
requires every title as its own argument. It requires equal clean/cover source
sizes, even dimensions, exact outer 3:4 ratio and width at least 1000 pixels.
Do not force a new single-photo input through this contact-sheet contract by
duplicating panels; adapt the affected exporter with focused tests if needed.

Bind each reviewed rectangle to actual source hash and dimensions, validate
integer in-bounds/non-overlapping boxes and cell count/order, and contain
each panel proportionally in an opaque 600x800 frame. Inspect source dividers
and the final assets: equal quadrants and valid outer ratio once hid a real
neighboring-scene strip. Never cover that error with blur or CSS.

Record input and retained-source SHA256 separately, source/edition/cast/title,
crop and content rectangles, output size/hash and exact inspection scope.
Retain previous input provenance and historical source sheets. A legitimately
changed framing manifest needs a versioned evidence trail; never normalize
its historical raw bytes merely to renew a receipt hash. Prefer additive new
batch evidence over global re-export. Preserve unrelated output bytes/revision
values. Generate catalogue/revisions only from completed reviewed outputs;
verify no stale extras, missing assets or incorrect extension mappings.

Generation brief essentials: one person per final scene, correct family cast,
strong varied pose, colourful but controlled set, visible full outfit/feet
and margin, correct owned garment construction and actual hem/layer order.
The owner requires a visibly unique pose for every distinct outfit across the
catalogue. Check the existing full-body poses while planning and inspect the
delivered set for duplicates; unique ledger names, changed head angles,
mirroring and recolouring do not qualify. Paired clean/cover images of the same
outfit may match. Preserve explicitly selected reference photographs as locked
anchors when assigning poses to the remaining outfits.
The clean edition has no lettering. The cover must spell `VALET de CHAMBRE`
exactly; the owner's later explicit correction supersedes the old CHAMBERE
artwork brief. Use local deterministic typography, not generated letters.
That correction is not permission to redesign the cover. The owner explicitly
rejected a cream mat, inset photograph, generic sans-serif caption and category
footer. Keep the photographic room full-bleed, the masthead oversized warm-ivory
serif, de small and italic, and the actual outfit headline elegantly overlaid.
Qualify complete representative covers against the supplied luxury reference
before batching. Tight source headroom must not cause lettering over the face
or a return to the rejected inset layout.
The former `scripts\render-editorial-brand.py` matte publisher is withdrawn:
it refuses publication and offers read-only historical rollback verification.
It is not a qualified new-cover production route. Preserve source-subject,
supporting furniture/wall/step, foot-contact and paired-photo identity while
qualifying a full-bleed replacement. An unchanged person cutout can still float
or lean on nothing after its supporting scene is removed. Historical
source sheets/receipts are not silently rewritten. The old paired exporter
refuses batches with active photographic/brand overrides rather than
resurrecting superseded art. Keep its exact unique outfit name.
The19 December active spelling correction is a separate immutable namespace:
`src\editorial-brand.json` binds56 word-local derivatives, while the independent
quality map retains the already-correct57th native cover. Shared
`editorialPath`/`editorialRevision` resolve these in UI and exports. The scoped
`scripts\repair-editorial-mastheads.py` tool stages legacy word repairs only;
do not treat its600px inputs or fixed header geometry as a template for new
garments. New artwork still needs reviewed native masters and paired covers.
Shoes, jewelry and sets are styling, not new inventory. Paired generation may
alter small details; never claim it is pixel-identical or an actual-wear photo.

## Tests and completion evidence

Use existing suites, adding behavioral cases to their actual executed entry
points. `npm test` currently explicitly runs `tests\wardrobe.test.ts`,
`tests\life.test.ts` and `tests\wardrobe-insights.test.ts`; a new standalone
file is not necessarily executed. Inspect configuration before adding a test.

| Evidence | Required checks |
|---|---|
| Domain | New IDs/metadata/ownership, exact candidate set and helpers, correct hem/layers, explicit score dispatch and bounds, no art/score borrowing, recommendation/Today behavior, whole-set Collection matching. |
| Private | New records survive reload/backup/export; legacy/historical fixtures survive unchanged; independent ratings and conflict/error paths stay visible. |
| Assets | New clean/cover/garment files decode, correct opacity/dimensions, true hashes/revisions/layouts/titles, no missing/duplicate paths or private originals in public tree. |
| Browser | Existing style card/variant selection, all new colours/hems, main cover versus clean galleries, garment-only Collection, exact Compose/Save/score/rating/tool/export flows and image-error path. |
| Access/layout | Desktop/mobile/short viewport, keyboard focus, native scrolling, no clipping or pager reversal after image load, reduced motion/transparency and readable fallback. |
| Growth | Counts derived from actual supported sets; measured capsule behavior and finite random/Today pools; no hard-coded branch accidentally treats new item as an old one. |

Useful focused entry points are `tests\wardrobe.test.ts`, `tests\life.test.ts`,
and `tests\browser\collection-builder.spec.ts`, `studio.spec.ts`,
`tools.spec.ts`, `personal-ratings.spec.ts`, `preferences-export.spec.ts`,
`today-picks.spec.ts`, `editorial-ui.spec.ts`. Inspect their exact cases before
choosing a selector. Keep historical-edition counts historical; revise only
assertions whose deliberately expanded current contract changed.

After required build/domain/browser gates, document actual results and visual
review separately. Remote full-catalogue network audits may be scoped
separately from ordinary interactive deadlines; do not loosen all tests.
For authorized publication use the current development manual's credential
runner as Zanark, intended reviewed changes only and actual-session trailers.
Verify issue/Project/backlinks, source SHA and exact deployment trigger.
Record deployment completion and new public assets against the real artifact
as separate follow-up, not a local integration blocker. If publication is not
authorized, deliver the verified local integration with that boundary explicit.

## Source-bound delivery and library synchronization

Read `.github\workflows\pages.yml`, `deploy-qualified.yml`,
`scripts\verify-qualified-release.py` and the actual qualification manifest.
The manual qualified workflow rebuilds its explicit pinned source, not whatever
inventory happens to be on main. Match that checkout, the verifier's reviewed
source/case/artifact contract and the receipt. The historical `e125162` receipt
has170 cases and666 files; those do not qualify a later garment. A new garment
needs a new exact source/artifact receipt and scoped integration gates, not edited
denominators or a reused green run. Preserve canonical static bytes across
checkout line endings without changing their substantive content.
The successful older deployment did not pass all live optical checks.
Preserve that failure evidence and the open wallpaper workstream.
Do not silently reimpose the historical broad/native/public gate as a routine
garment-addition prerequisite, and do not weaken unrelated optical assertions.
Report a workflow that still binds an obsolete source as a publication blocker;
do not dispatch it and claim that the new garment was deployed.

Record the protected localhost PID/start time/served directory and complete
candidate hashes. Qualify in a disposable test lane. Do not restart the user
server, overwrite resources it can load mid-build or invoke an obsolete
promotion helper. Verify actual served bytes after an authorized switch.

If the task requests skill-library publication, use its current registration,
documentation profile and portable-payload generator/validators. Copy exact
instruction/support bytes, bind to the real website source commit, and protect
unrelated dirty files. Check canonical discovery, both repositories' remote
heads and asset delivery separately. No private garment originals, receipts,
context stores or credentials belong in the library payload.

Use the installed CLI's `copilot skill list --json` from the actual website
checkout to verify native discovery: assert `add-wardrobe-garment`, source
`project`, enabled state and the expected directory. The CLI can report invalid
YAML yet return zero with that entry omitted. Quoted or folded descriptions
keep colon-space text valid. Do not confuse catalogue presence with a reload
of an already-running host, or fix unrelated personal-skill diagnostics.
