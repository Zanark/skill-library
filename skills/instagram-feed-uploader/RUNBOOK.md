# Instagram Feed Uploader runbook

Read `Instagram\README.md` in the selected uploader checkout for setup and
the exact CLI contract. Have producers use its `feed-package-template.html`
for a version 2 export: one root `index.html` and the referenced `media\`
tree. Photos, ordered carousels and vertical Reels with separate covers may
share a delivery. For a split batch keep `batch.json` and every ZIP together.
Use `batch.json` for delivery-wide commands and the containing ZIP for
`inspect`, `stage`, and `verify-post`. Do not run scripts from delivered HTML.

From the uploader's `Instagram` directory:

| Intent | Arguments after `npm --silent run uploader --` |
|---|---|
| Verify input offline | `preflight "<delivery>" --json` |
| Read prior attempts offline | `status "<delivery>" --json` |
| Preview the whole delivery for an account offline | `plan "<delivery>" --account "<handle>" --json` |
| Stage one post without sharing | `stage "<zip>" --account "<handle>" --post "<id>"` |
| Publish the planned whole delivery | `publish "<delivery>" --account "<handle>" --expect-sha256 "<plan-sha256>"` |
| Check a known permalink without sharing again | `verify-post "<zip>" --account "<handle>" --post "<id>" --permalink "<url>"` |

Use identical repeated `--post` flags on `plan` and `publish` when targeting
a subset. The delivery must name the same account; `--account` cannot
override it. Login and staging do not publish; staging may still transfer
media to Instagram. Keep account-specific profiles and the local attempt
history intact. A recorded attempt without verification is a reason to
reconcile, not to click Share again.
