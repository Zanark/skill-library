---
name: onboard-garment-action
description: >-
  Prepare and publish a reviewed public-safe owned-garment request through Valet
  de chambre's experimental GitHub Actions pipeline. Use only for explicit
  garment Actions onboarding or its rehearsal: known long/short tops and the
  explicitly qualified navy corduroy shacket construction,
  or the closed four-hoodie/four-cargo-jogger Hoodie Fever batch,
  exact authored composition assessments, draft visual review and hashes,
  parallel Windows packages, one scoped qualification, frozen-source publication
  and direct Pages deployment. Separate from add-wardrobe-garment; no arbitrary
  new construction, mixed new long/short batch, private references or new unrated
  dedicated editorials.
---

# Onboard a garment through GitHub Actions

This is the owner's **separate experiment**, not a replacement for, extension
of, or permission to edit `add-wardrobe-garment`. Use it when the owner explicitly
requests the Actions route. Ordinary wardrobe integration remains with the
existing skill. Skill maintenance alone never adds a garment or starts a run.

Read the complete runbook at
`C:\devdesk\homedesk\skill-library\skills\onboard-garment-action\RUNBOOK.md`.
In the website checkout, also read `AGENTS.md`, `docs\GARMENT-ACTIONS.md`,
`scripts\onboard-garment.mjs`, `scripts\prepare-garment-package.py`,
`scripts\check-garment-onboarding.mjs` and
`.github\workflows\onboard-garment.yml`. The actual source contract wins over
these instructions if implementation changes; stop and report drift.
The installed instruction depends on this library checkout for support;
the bulk installer rebases its support prefix. It bundles no website runtime.

## Authority and inputs

- Operate only in the verified `Zanark/Valet-de-chambre` checkout and only on
  explicitly owned garments. Preserve stable IDs, private records, local photos,
  exact existing editorials, ordered layers and both hems.
- The pipeline handles `category: top`, known `long-sleeve`/`short-sleeve`
  models, optional `waffle`/`vertical-rib` texture and `crew`/`henley` neckline
  (no short-sleeve henley). These enum checks are not proof that arbitrary
  construction is supported: registered templates must represent it honestly.
  New bottoms, jackets, dresses, geometry, masks or constructions need separate
  implementation authority. Never relabel them to pass the validator.
- One deliberately implemented outerwear exception is
  `navy-corduroy-shacket`, navy `#161827`, `model: shacket`,
  `texture: corduroy`, `neckline: spread`. Shared `src/shacket-style.json`
  scopes eight smooth crews and five denim/cargo bottoms. Recipes use
  `[inner, actual outer, bottom]` and `--outer-<outerId>`; the inner is tucked,
  outer open/untucked. Registered shacket bases keep the navy outer unmasked.
  Other colours/cuts require new qualified photo/mask support, not enum reuse.
- New long- and short-sleeve additions **must use separate runs**. After the
  first run updates inventory, derive and review the second against that
  inventory so cross-layer combinations are included. Same-construction pending
  requests may share a run, subject to complete exact reviews.
- The deliberately implemented Hoodie Fever exception reads
  `src/hoodie-style.json`: four exact plain oversized hoodies and four exact
  heavy-duty baggy cargo joggers. Strict fixed colour/family/construction checks
  admit only those IDs. All missing partners must be selected together;
  pending facts are not installed inventory. Each request has four untucked
  standalone recipes and shared endpoint assessments must agree, yielding
  sixteen unique pairs. No straight-fit jeans, tucks or layers. Other
  constructions still require deliberate implementation, not enum reuse.
- Each request is `onboarding\requests\<id>\manifest.json` plus the exact
  public-safe `product.png`: 600x800 RGBA, transparent margins/corners and opaque
  fabric. No people, private supplied references, remote URLs, credentials or
  original private captures enter Git or Actions artifacts.
- Manifest v1 requires explicit ownership, public-safe declaration, actual
  preparing-session UUID, garment metadata with size unknown unless confirmed,
  product SHA-256/provenance, actual visual-review evidence, four reviewed
  output hashes and every exact composition's authored assessment and separate
  recommendation. Derive recipe keys from the entrypoint, never from a guessed
  count. Use the website's `fashion-scoring` skill for assessments.

## Execute the experiment

1. Establish authorized request scope and publication intent. Inspect clean/
   dirty state; never absorb another session's changes. Measure from the real
   owner request, retaining failed attempts. Read the source before promising
   supported construction or batching.
2. Author the public-safe request. Use `describe`/the exported `recipes`
   function to derive all ordered combinations and hems against current
   inventory. Supply all five rubric components, specific evidence and honest
   limitations for each; recommendation rank/status is not an AI total or a
   personal rating.
3. Generate an explicitly unreviewed **draft**, inspect its actual product
   editions and complete photographic previews, then save actual reviewer/date/
   findings and output hashes. Bootstrap hash placeholders only as described
   in the runbook; placeholders never establish review or publication readiness.
   Run non-draft preparation again to reproduce reviewed bytes. A contact sheet
   is an index, not proof of unseen native detail. Never invent visual approval.
4. Validate the selected plan. `verify-existing` is a nonpublishing rehearsal
   matching an existing garment exactly; never mix it with `add`.
5. Commit/push the reviewed public request and required pipeline implementation
   only when authorized, using the manual's scoped credential runner as
   `Zanark`. Verify that user first. Use per-command Git identity and the actual
   session trailers; do not alter global credentials/identity or force push.
   Request-path pushes to trusted `main` start publication automatically.
   Manual dispatch defaults `publish=false`; set `publish=true` only under
   explicit authority. Do not separately dispatch a duplicate publication.
6. Capture the started run's URL/ID and return to queued garment work; do not
   wait on or watch each run. The owner explicitly defers outcome checks to a
   later batch. Hosted stages remain `plan -> prepare -> validate -> publish ->
   deploy`. Preparation is
   a Windows matrix (maximum four parallel requests). Validation integrates
   once, tests package/workflow/preparation guards and qualifies the exact
   scope through **npm**, not bare Node:

   ```powershell
   npm run onboarding:action -- check --prepared .local\prepared
   ```

   This needs npm's `npm_execpath`. It runs one build/domain pass plus scoped
   environment, exact garment desktop/phone and isolated automatic-tools E2E
   cases. Qualification sets `VALET_ONBOARDING_IDS` to the prepared IDs so
   golden-image tests do not require unrelated historical `.local` previews.
   Keep hash-bound onboarding/template JSON LF-normalized. Do not bolt on
   unrelated wallpaper/native/full-audit gates.
7. Let the publisher restore the frozen validated source, verify tree/diff/
   asset hashes and unchanged remote `main`, commit only allowed integration
   paths, push normally and read back its SHA. It never rebuilds. The separate
   Pages job deploys the already-qualified artifact directly: an Actions-token
   source push is not relied on to trigger another workflow.
8. Report local qualification, request/source commit, push, run URL, deployment
   initiation/completion and independent public readback as **separate states**.
   The owner's routine priority is validated integration plus authorized
   commit/push/deploy initiation. Public readback is follow-up, not a blocking
   full-site wallpaper audit and never an invented success.

Nonblocking work does not remove publication serialization. Prepare subsequent
assets and requests while a run proceeds, but do not advance trusted `main`
under an in-flight publisher's planned-source check. At a later publication
boundary, use the actual updated inventory for cross-layer coverage and batch
compatible pending requests. Never weaken the stale-main guard to claim that
several conflicting publishers completed.

## Image, rating and failure boundaries

Product references may be generated with appropriate separate image authority;
label them approximations, not actual owned-garment photographs. Photographic
quick-look templates preserve shading and all unmasked pixels, reuse each
style/hem base and retain fabric/cut limitations. They are not dedicated
editorials or evidence of wear, fit, likeness or new distinct poses.
Grid cards remain garment boards, not a new raster per combination; model
previews appear only after opening. Existing exact editorials always win and
their failures stay visible without silent template substitution.

**No new unrated dedicated editorials.** New dedicated production requires that
exact ordered outfit's readable, durably saved personal rating >=3/5 and
separate production authority. AI rubric points, visit-only/unavailable ratings
and template coverage cannot satisfy this. This pipeline does not produce them.

On missing input, unsupported construction, incomplete keys, stale main,
changed hashes, missing exact E2E cases, failed preparation or qualification:
stop publication, preserve diagnostics and state the actual failed/not-run
stages. Never edit reviewed hashes to disguise differing output. Rebase/
reprepare/review against current inventory after main advances; never force.
No browser runtime AI, server, accounts or daily questionnaires are introduced.

## Partial-publication recovery

A publisher failure can occur **after source was pushed**. Check the actual
remote commit/trailer and originating job results before repeating anything.
Qualification now captures distribution hashes while `dist` exists; the
publisher consumes that manifest without rebuilding or reading missing `dist`.

For already-published source with successful original validation, use the
explicit trusted-main recovery dispatch only: `publish=true`, both
`recover_run_id` and full40-character `published_sha`, and no new `request`.
The workflow must verify the original same-repository/main onboarding run,
successful validation, failed publication, frozen source tree equal to the
published commit, planned parent and exact `Onboarding-Run` trailer. Current
main must be a safe descendant with the built application/assets unchanged,
and must not drift before deployment. Reuse that original run's frozen
qualification and Pages artifact; no new image generation/review, UI rerun,
integration, source commit or rebuild is needed. Missing/expired artifacts or
failed trust/tree/drift checks block recovery, not justify silently rebuilding.
Recovery initiation, deployment result and public readback stay separate.

## Current worked request and maintenance

As observed on 2026-12-21, `deep-black-oversized-tee` has **65 compositions**:
five bottoms x (standalone untucked + tucked + eleven owned long-sleeve inners).
It is the owner's black oversized waffle short-sleeve crew top; size remains
unknown. Reused bases approximate its oversized cut. Hosted run50850602903
passed preparation and scoped validation and pushed garment source2643dcb;
its publisher then failed reading absent `dist` for the receipt, so deployment
was skipped. This is the dated first-attempt result from 2026-12-21, not the
current delivery state. Consult the repository's
[delivery evidence](https://github.com/Zanark/Valet-de-chambre/blob/main/docs/releases/actions-deep-black-oversized-tee.json)
for subsequent recovery, deployment and public-readback status.

Synchronizing this new skill publishes only instructions/support and registries,
not website inventory or workflow outcomes. Keep `add-wardrobe-garment` files
byte-for-byte unchanged. Reconcile this skill's source-contract hashes,
catalogues, provenance and portable payload after reviewed changes. Validate
an isolated intended library snapshot, excluding unrelated dirty files, and
verify native project discovery with `copilot skill list --json`. A restarted/
reloaded host may be needed for new discovery; never restart the owner's host.
