# Garment Actions operating runbook

Normative routing and safety rules are in [SKILL.md](SKILL.md). This runbook
documents the source observed through 2026-12-22, not a completed hosted run.
Implementation fingerprints and the baseline commit are recorded in
[SOURCE-CONTRACT.json](references/SOURCE-CONTRACT.json). Source paths below
are relative to the **website**, not bundled library scripts.

## 1. Route and establish scope

Use for an explicit "onboard this owned garment with GitHub Actions" request,
an Actions rehearsal, or maintenance of that experiment. Do not select it
merely because a normal wardrobe request mentions a garment.
Never edit the existing `add-wardrobe-garment` skill to install this experiment.

Required website inputs:

- Actual owned garment and stable kebab-case ID; confirmed construction,
  approximate hex colour, supported colour family and size only if known.
- Reviewed, distributable, garment-only 600x800 RGBA product source.
- Authored public-safe manifest with exact composition evidence.
- Existing template/photo/mask registry and dependency locks.
- Actual preparing-session UUID and real reviewer/date/findings.
- Explicit publication authority before request-path push or publishing dispatch.

The implementation permits only top models `long-sleeve` and `short-sleeve`,
textures `waffle`/`vertical-rib` or omitted, neckline `crew`/`henley` or omitted
(not short-sleeve henley). Palette families are `charcoal`, `white`, `sand`,
`lilac`, `red`, `pink`, `brown`, `olive`, `grey`, `navy`, `blue`, `denim`, `black`, `maroon`,
`green`. These values do not promise faithful geometry for every possible top.
Unsupported new garment type/cut/neckline needs separate design and
implementation work, not a misleading enum.

The22 December Hoodie Fever extension is a second bounded exception.
`src/hoodie-style.json` lists exactly four plain oversized hoodies (black,
pink, green, light blue) and four heavy-duty baggy cargo joggers (black, grey,
beige, brown). The controller fixes each ID's colour, family and construction:
`top`/`hoodie`/`hooded` or `bottom`/`cargo-jogger` without a neckline/texture.
Sizes remain unknown. The final cargo pockets are two stacked on one leg and
one on the other; ordinary hip pockets remain separate. The owner selected a
normal standing light-blue-hoodie/black-jogger photograph after rejecting the
breakdance directions. Reused recoloured poses are previews, not sixteen
dedicated editorials or new personal ratings.

Each endpoint request owns four exact standalone untucked recipes, forming
sixteen unique pairs. Keys are `top--bottom`, with `--untucked` on preview
identities and template `hoodie-untucked-cargo-jogger`. No straight-fit jeans,
old straight cargos, layers or tucked hoodies enter that style. Other112
new-item standalone pairs are outside this first edit, not a universal fashion
ban. Pending partner facts permit preparation but do not install garments:
validation requires every missing partner in the same selected batch, or
already registered. Both endpoint manifests must agree on each shared exact
assessment. Ordinary new long/short mixtures still require separate runs;
legacy recipes keep their actual denim/cargo scope.

The22 December shacket extension is a deliberately bounded exception:
`category: outerwear`, exact ID `navy-corduroy-shacket`, colour `#161827`,
`model: shacket`, `texture: corduroy`, `neckline: spread`. It adds40 open
arrangements from the shared eight smooth crew inners and five denim/cargo
bottom IDs in `src/shacket-style.json`. The inner is tucked; outer open and
untucked. Keys use `--outer-<actual outerId>` and ordered pieces are
`[inner, actual outer, bottom]`, never historical skater colour aliases.
Joggers are owner-excluded for that style. Other inners are outside its first
edit, not universally incompatible. New registered `shacket-jeans` and
`shacket-cargo` photographs keep the navy corduroy unmasked and recolour only
the smooth inner centre and trousers. Do not admit another colour/cut while
silently retaining the navy photo; implement and qualify its photographic
support separately. The existing original onboarding skill remains unchanged.

Website commit `8af053ad9b4a43b40ede28ba0e24c332e0b39751` adds `blue` to
both the wardrobe family type and controller allowlist. Its focused package
guard accepts `blue` with `#9bc6dc` and still rejects `unregistered-colour`.
The owned `light-blue-long-sleeve` request is a smooth long-sleeve crew top:
omit `texture` (do not label it waffle or vertical-rib), keep `size: null`,
and retain family `blue` rather than relabelling it `navy` or `denim`.
Its recorded request has 35 exact compositions against that commit's inventory;
derive keys again for later inventory. This source/request observation does not
establish hosted qualification, garment integration or deployment.

`validateBatch` rejects new long- and short-sleeve additions in one run.
Publish one construction first, then regenerate the next request's full
cross-layer coverage against updated inventory. Same-construction requests
can share a matrix/qualification. Empty manual selection chooses all pending
requests, so inspect the plan; it is not an unrestricted mixed-batch feature.

Dependencies: Node22/npm, Python3.12 and
`scripts\requirements-onboarding.txt` in the workflow; compatible local
Windows tools when reproducing bytes; Edge locally and Chromium in CI via
the existing Playwright setup. Restore only missing/changed dependencies.
Never change another browser profile or restart the owner's browser.

## 2. Author the request, not generated success claims

Paths:

```text
onboarding\requests\<id>\manifest.json
onboarding\requests\<id>\product.png
```

Manifest v1 top-level fields are exactly `schemaVersion`, `mode`, `garment`,
`ownership`, `publicSafe`, `sessionId`, `product`, `review`, `compositions`.
Unexpected fields fail validation. `mode` is `add` or `verify-existing`.
For add, the ID must not exist; verify-existing must match the existing garment
object exactly. The request-folder ID must match garment ID.

- `garment`: `id`, `name`, `category`, `color`, `family`, `detail`, `size`,
  `model`, optional `texture` and `neckline`. Category is `top`, except for
  the exact supported `outerwear` shacket described above.
- `ownership`: `confirmed: true`, concise public-safe `evidence`.
- `publicSafe: true`; `sessionId`: actual preparing session UUID, not a
  guessed identity or the example's session reused by another operator.
- `product`: exact repository-relative request `path`, byte `sha256`,
  truthful `provenance`. No URL, arbitrary source path, symlink or escaped
  checkout. Verify-existing alone also permits the exact existing transparent
  product WebP path.
- `review`: `reviewer`, ISO date `reviewed`, honest `notes`, `outputs` hashes
  for `opaque`, `transparent`, `outlined`, `templates`.
- `compositions`: exact recipe-key map. Each entry has `recommendation`
  and `assessment`; no personal rating is written here.

Recommendation: `title`, `mood` (`everyday`/`minimal`/`statement`), `reason`,
integer `score` 0..100, `status` (`recommended`/`held`), `principle`,
`focalPoint`. Assessment: five integer `points` with maxima `[30,20,20,15,15]`,
specific `note`, `version`, ISO `reviewed`, `reviewer`, `evidence`.
Fashion-scoring supplies rubric interpretation. Recommendation rank is
separate from the summed authored assessment, and neither is a personal score.
Avoid mechanical duplicate reasoning across unlike hems/layers.

Use the exported `inventory`/`recipes` functions in
`scripts\onboard-garment.mjs` to derive pending keys before authoring.
`describe` validates a completed manifest and returns its recipes:

```powershell
node scripts\onboard-garment.mjs describe --request deep-black-oversized-tee
node scripts\onboard-garment.mjs plan --request deep-black-oversized-tee
```

Do not pass `--request` to `check` expecting it to narrow packages: check
reads the entire `--prepared` directory. Keep only the selected run's request
subdirectories there.

## 3. Draft, inspect, bind hashes, reproduce

Preparation first invokes `describe`, including manifest validation.
Consequently **even `--draft` requires syntactically valid 64-lowercase-hex
review output hashes**. For a genuinely new draft, use explicitly unreviewed
notes and temporary all-zero hashes, never a false approval. Complete the
other required manifest fields and compositions first. The temporary review
date/reviewer denotes draft preparation, not claimed visual acceptance.
The draft is private `.local` material and must not be submitted for publication.

```powershell
python scripts\prepare-garment-package.py --id deep-black-oversized-tee --output .local\onboarding-draft\deep-black-oversized-tee --draft
```

Inspect the three actual product editions, `review.png`, and photographic
previews under `previews` (open native detail where necessary). Cover every
distinct outfit/hem/layer rather than inferring correctness from a count,
file hash, label or a sampled first row. Check readable garment colour,
neckline, texture, sleeve/hem cut, transparent margins, complete silhouette,
outline/shadow, template fabric/cut limits, unchanged skin/background/shoes
and unmasked pixels. Do not declare owner acceptance from an agent review.

Draft preparation writes `prepared.json` with `status: unreviewed`, exact
output hashes, manifest hash, composition/preview counts, provenance and
`newDedicatedEditorials: 0`. Its contact sheet is review material, not proof
that review occurred. Record real review findings/reviewer/date and the four
measured hashes in the manifest only after inspection.

Reproduce in the final prepared root **without `--draft`**:

```powershell
python scripts\prepare-garment-package.py --id deep-black-oversized-tee --output .local\prepared\deep-black-oversized-tee
```

This rerun binds `prepared.json` to the final manifest hash and fails if any
output differs. Draft's manifest hash is obsolete after review fields change.
Do not manually convert its status to reviewed or copy stale prepared receipts.

Outputs: lossless `opaque.webp`, `transparent.webp`, `outlined.webp`,
`templates.json`, full `previews\*.png`, `review.png`, `prepared.json`.
The source must have transparent corners and alpha extrema 0 and255.
Opaque uses `#f3f2ef`; outlined uses the existing outline helper. Templates
reuse registered 600x800 fictional-model bases/masks, verify base hashes,
perform garment-only linear-light recolouring, preserve unmasked RGBA and
deduplicate identical preview compositions. Template metadata records base,
mask and preview hashes plus Pillow/NumPy versions and approximation limits.
The template JSON is written with explicit LF newlines so the reviewed metadata
hash does not depend on Windows text newline translation. Website Git attributes
also enforce `eol=lf` for `onboarding/**/*.json` and garment-source
`*-templates.json`; regenerate and review metadata hashes after a genuine
newline correction rather than changing unchanged product raster hashes.
Hash drift across environments is a review/reproduction blocker, not permission
to rewrite approved values without inspecting new bytes.

No new board raster is stored per combination. Photographic templates are
reused pose previews, not newly generated editorial photographs. Exact existing
editorials retain priority, including low-rated ones. Their failures must be
visible and cannot silently fall back.

## 4. Local rehearsal and scoped qualification

`verify-existing` requires an exact existing garment and full reviewed package.
It can prepare/integrate/qualify, but never publish/deploy. Do not mix it with
add packages. Published registered requests are immutable by manifest hash;
do not amend them as an update API.

In an isolated intended website snapshot, with only this run's prepared
subdirectories:

```powershell
node scripts\onboard-garment.mjs integrate --prepared .local\prepared
npm run onboarding:action -- check --prepared .local\prepared
```

The npm environment is required. Bare `node ... check` fails because it lacks
`npm_execpath`; never fake that variable to bypass the contract.
Do not run integration into another session's dirty checkout.

Integration updates the onboarding registry/generated adapter, product
manifests, revision map and new product/source/template files. It refuses to
overwrite existing product history. It writes ignored
`.local\onboarding-integration.json` with base SHA, request IDs, exact allowed
paths and rehearsal state. Qualification validates reviewed packages, calls
the existing scoped onboarding checker once with all exact IDs and then
records qualification, Git diff hash and hashes of each allowed source path.

The checker runs `npm run build`, `npm test`, and `npm run test:e2e` for
environment/storage failure cases, requested garment desktop/phone cases plus
inventory, and a separate automatic-tools browser process. Missing, skipped,
retried, failed or empty selected tests fail; every ID needs an exact onboarding
case. It sets `VALET_ONBOARDING_IDS` to the requested prepared IDs so
golden-image E2E covers only those IDs. Unrelated full-suite runs must not
require historical ignored `.local` previews. The qualified input fingerprint
must remain unchanged.
Do not add `--full`, unrelated native wallpaper exports or full-catalogue
optical gates to routine publication. Keep the existing assertions intact.

When extending pipeline/palette coverage, preflight domain tests against an
**actual isolated integration**, not baseline-only `npm test`: generated
long-sleeve counts and curated statuses must participate. Derive counts from
the full inventory; baseline-filter only historical review assertions.
Preserve curated eligibility unless explicitly changing it: unpictured new
rows stay `held` with recommendation rank `0`, independently of rubric points.
This cheap extension preflight does not mandate repeated local build/browser/
full-site suites for normal requests. Hosted scoped qualification remains
authoritative; avoid duplicated or unrelated gates.

Blue request run [50861938464](https://github.com/Zanark/Valet-de-chambre/actions/runs/50861938464)
failed domain tests (85 passed, 16 failed): hardcoded legacy counts/review
scopes and accidentally recommended unpictured rows expanded the curated edit.
The owner reports all 101 domains pass after isolated integration of the
correction. Keep the original run failed; this is not a hosted retry pass.
Retain garment, assessment points, images and reviewed image hashes unchanged.

## 5. Initiate the authorized run promptly

Use the development manual's scoped credential runner:

```powershell
$runner = 'C:\devdesk\homedesk\skill-library\skills\development-documentation-manual\scripts\with_github_token.py'
python $runner -- gh api user --jq .login
```

Require `Zanark`. Keep secrets out of logs, manifests, support and artifacts.
Stage only reviewed intended paths; use per-command identity
`-c user.name=Zanark -c user.email=zanarkdev@gmail.com` and required
`Co-authored-by`/actual `Copilot-Session` trailers. Never change shared Git
identity/credentials. Inspect/fetch current main and ancestry before a normal
push; do not force, reset or incorporate unrelated dirty work.

A push to website `main` changing `onboarding/requests/**` triggers the run
and authorizes the workflow's configured publishing branch. Therefore do not
push a draft just to obtain a free preview. Manual dispatch is an alternative:

```powershell
python $runner -- gh workflow run onboard-garment.yml --repo Zanark/Valet-de-chambre --ref main -f request=deep-black-oversized-tee -f publish=false
```

`publish=false` qualifies only; omit/false is the default. Under separate
publication authority, `-f publish=true` enables source publication and Pages.
Do not dispatch again if the request-path push has already initiated the
intended run. Do not claim initiation without an actual run URL/ID.

Capture the started run's URL/ID, then return to queued garment work: the
owner explicitly requests no waiting or watching each run. Review outcomes
together in a later batch; an initiated run is not a successful one. Stopping
a local watcher does not cancel the remote run.

Nonblocking work does not remove publication serialization. Prepare queued
assets and requests without advancing trusted `main` under an in-flight
publisher's planned-source check. At safe publication boundaries, derive and
review cross-layer recipes against the actual updated inventory and batch only
compatible pending requests. Preserve separate long/short runs and the
stale-main guard; never race publishers or weaken their checks.

## 6. Hosted state machine

- **plan**: trusted repository plus `refs/heads/main`, exact event SHA checkout,
  Node22/npm restore, workflow-boundary tests, validated pending selection;
  no request is a no-op, not an onboarding success.
- **prepare**: Windows matrix by request, max parallel4, fail-fast false,
  Python3.12/pinned dependency list and Node22; non-draft preparation must
  reproduce reviewed hashes. Partial output is retained on failure.
- **validate**: Windows, merged selected packages, package/workflow and Python
  preparation tests, single integration, exact plan ID/base check, scoped npm
  qualification and a single static build. Freezes allowed source bytes plus
  source tree, qualified diff and asset hashes; uploads publication inputs,
  diagnostics and (publishing runs only) `dist` as Pages artifact.
- **publish**: isolated Windows checkout at the original planned SHA; restores
  frozen bytes, rechecks paths/hashes/diff/tree/IDs and qualification. No
  re-integration or rebuild. Script requires trusted Actions/main/repository,
  original base SHA and unchanged qualified integration. Remote main must still
  equal base SHA, with no unexpected changed path. It commits only integration
  paths under the owner identity/session trailers, pushes without force,
  verifies remote source SHA and writes a publication receipt.
  Distribution hashes are captured during qualification while `dist` exists;
  the isolated publisher reads that manifest, not an absent local distribution.
- **deploy**: separate Ubuntu Pages job needs source publication, uses
  `actions/deploy-pages@v4` directly with Pages/OIDC environment permissions.
  This avoids expecting the Actions-token commit to trigger another Pages
  workflow. All runs share `wardrobe-pages`, with cancellation disabled.

  The ordinary `pages.yml` ignores pushes containing only request packages,
  this new skill, docs, TODO or its specified tracking script, avoiding duplicate
  full audits for those changes. A bootstrap that also changes application/
  workflow code still triggers ordinary Pages. Its exact competing run needs
  explicitly scoped handling by the publishing owner; do not cancel every Pages
  run or assume a stale-source deploy guard exists without reading current
  `pages.yml`. No cancellation or ordinary-Pages guard outcome is established by
  this skill release.

Artifacts retain seven days. They are public-safe by construction, not a safe
place for private reference images. Website source receipts live in `.local`
and are not deployed.

## 7. Partial publication: reuse the qualified artifact

The first hosted run
[50850602903](https://github.com/Zanark/Valet-de-chambre/actions/runs/50850602903)
completed preparation and scoped validation successfully, then pushed source
`2643dcbec16d723cba9b82e847e75bac8eede6db`. Publication subsequently failed
enumerating absent `dist` for its receipt, and deployment was skipped.
GitHub job results and the exact commit/parent/run trailer were read back on
2026-12-21. The run's overall failure must not erase the actual source push or
be called deployment success.

Do not regenerate images, repeat visual/UI qualification, reintegrate or
republish the garment merely to finish deployment. The corrected normal path
captures distribution hashes before source publication. For this already-pushed
source, the explicit artifact-recovery path is separate from pending requests:

```powershell
python $runner -- gh workflow run onboard-garment.yml --repo Zanark/Valet-de-chambre --ref main -f publish=true -f recover_run_id=50850602903 -f published_sha=2643dcbec16d723cba9b82e847e75bac8eede6db
```

This command is a procedure, not evidence that recovery has been dispatched.
Use it only with deployment authority and the published recovery-capable
workflow. Leave `request` empty; both recovery inputs are required.

Recovery verifies:

- Trusted same repository, workflow ID/path, main branch and supported original
  event; completed failed original run, successful `validate`, failed `publish`.
- Exact full published SHA is an ancestor of dispatch main. Its sole parent
  equals the original planned SHA; frozen `sourceTree` equals that commit's
  Git tree, and its `Onboarding-Run` trailer names the original run exactly.
- Original integration is qualified, not a rehearsal, with matching planned
  SHA and IDs. Current main still matches the remote and differs only in the
  recovery workflow's explicit safe maintenance allowlist. Runtime, assets,
  package inputs and the already-built application remain unchanged.
- Only the originating run's `onboarding-publication-inputs` and `github-pages`
  artifacts are downloaded. The original static tar is safely extracted with
  bounded count/size, no path escape or links, and a required `index.html`;
  no package code, npm build, image generator or UI test is executed.
- The original qualified Pages files are reuploaded for this recovery run,
  then deployed directly. Remote main is checked again before deployment;
  any intervening drift blocks it.

Missing/expired artifacts, failed provenance/tree checks or changed application
bytes block this recovery. Do not silently substitute a new build or widen the
allowlist. Record partial-publication evidence and obtain a separately scoped
plan if original evidence is unavailable. The skipped deployment above is
first-attempt history from2026-12-21, not the current delivery state. Consult the
[repository delivery evidence](https://github.com/Zanark/Valet-de-chambre/blob/main/docs/releases/actions-deep-black-oversized-tee.json)
for subsequent recovery/deployment and independent public-readback status.

## 8. Failure and delivery ledger

Stop publication for unsupported construction, mixed new sleeve models,
missing/extra composition keys, malformed/unknown fields, duplicate additions,
symlink/hash failures, unreviewed/different output, absent exact browser cases,
unexpected changed source, or stale remote main. On stale main, plan against
current inventory and reprepare/review/requalify in a fresh run; never force.
Preserve actual errors/partial receipts rather than relabelling a failure.

Report independently:

```text
Request IDs / real original-request timestamp:
Ownership + supported construction / limitations:
Product provenance + source hash:
Exact composition count / authored review version:
Visual review evidence + four output hashes:
Qualification receipt / passed, failed, not-run:
Request commit + push:
Hosted run URL / current stage:
Published integration commit + verified remote SHA:
Pages initiation / result:
Independent public readback: not performed | evidence
New dedicated editorials: 0
Unfinished work / explicit blockers:
```

The owner's routine boundary prioritizes validated local integration,
authorized commit/push and exact-source deployment initiation. Publication,
deployment success and independent public readback are distinct claims. Do not
block initiation on an unrelated whole-site/wallpaper audit, and do not call
an initiated/queued job a successful deployment.

## 9. Worked example, counterexamples and maintenance

`deep-black-oversized-tee` (2026-12-21): explicitly owned black oversized
waffle short-sleeve crew T-shirt, size unknown. Its then-current inventory
requires65 recipes:5 bottoms x (2 standalone hems +11 long-sleeve inners).
Review the actual preview colours and full coverage; oversized fit remains
approximate on reused photographs. The manifest's reviewed values are evidence
of a recorded agent review, not independent human approval or a hosted result.
No private supplied references are copied and no new dedicated editorial is
authorized by those authored scores.
The first hosted run qualified and published source but failed before deploy;
see section7 for that dated result and the link to subsequent delivery evidence.

Counterexamples:

- A new jacket labelled long-sleeve top: unsupported; stop for separate work.
- One new short and one new long in one run: rejected; split runs, update
  inventory, then derive/review new cross-layer keys.
- Draft hashes copied into status reviewed without inspection: invalid review.
- Template or AI score >=3 used as personal rating: no editorial authority.
- Main advances after qualification: no push/deploy of stale frozen source.
- Library skill push reported as website deployment: false; separate receipts.

After implementation changes, compare actual entrypoint, package script,
workflow and scoped checker to the recorded fingerprints. Update only this new
skill/support and its registries; never patch the old skill as a shortcut.
Validate the **intended clean library snapshot** with
`scripts\Validate-SkillLibrary.ps1`, portable checksum build/verify, installer
rebasing into isolated project-local staging, and native
`copilot skill list --json` from a `.github\skills` fixture. Preserve other
authors' dirty implementation bytes and exclude them from portable metadata.
These instruction qualification checks do not run the website pipeline.
