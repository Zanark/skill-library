# Research and design basis

Reviewed 2026-12-08. This is an original repository-authored procedure and a
metadata helper, not a copied upstream skill or implemented archival service.

## Primary guidance actually consulted

| Source | Reviewed material | Design consequence and limit |
|---|---|---|
| [Git bundle documentation](https://git-scm.com/docs/git-bundle) | Purpose, description, object/ref format, verification and ref selection | Bundle verification checks Git prerequisites; a bundle is not all working files, external state or semantic privacy clearance |
| [GitHub: Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) | Full overview and pointer description | A Git pointer is not its payload; restore actual objects rather than assuming an archive/clone has them |
| [GitHub: remove sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) | Initial removal/history/exposure guidance | Rotate exposed credentials first; deleting today's copy does not retract history, forks or clones; no automatic history rewrite |
| [age project README](https://github.com/FiloSottile/age#readme) | Encryption/decryption overview and public-recipient/private-identity distinction | Prefer an existing maintained approved workflow; do not invent crypto or put a private decryption identity beside public ciphertext |

These public references explain mechanisms, not authorization to export
confidential material. Current provider limits, client versions and target
policy must be checked at actual execution. No age installation, encryption
test, new key, public encrypted upload or real project restore was performed
to author this package.

## Existing repository mechanisms

- `scripts\verify_portable_payload.py` builds/verifies an explicit public
  checksum catalogue and rejects protected paths. This is byte verification
  for its selected payload, not a classifier of all private content.
- `docs\PORTABILITY.md` separates public implementations from private original
  state and requires isolated restore. Historical backup descriptions do not
  prove a backup still exists or was uploaded.
- `skills\folder-heatmap\scripts\folder_heatmap.py` supplies prior art for
  metadata-only enumeration, explicit errors and link/reparse refusal. Its
  top-N presentation and aggregate nodes are not a complete preservation ledger.
- `skills\development-documentation-manual` supplies explicit evidence,
  ownership, tracking and publication-authority boundaries.
- `context-offload`/`context-mesh` own live continuity and base resolution.
  Public handoff export must not mutate sibling context or invent native
  session-import guarantees.
- The complete active project-learning thread was consulted, including the
  December8 CompilerOTG public-continuity correction. Its author reports that
  startup guidance must find the public edition when private context is absent.
  This informed an explicit bootstrap/fresh-clone discovery gate here; it is
  attributed peer evidence, not an independent review of that application.

## Current commission versus safe implementation

The user explicitly wants local-checkout disappearance to be the default
assumption, including loss of the original Agency chat. The procedure therefore
requires remote recovery of approved context and every required irreplaceable
input, not just pushing application source.

The requested hidden same-repository decryption key is **not implemented**.
Public instructions and equally available key material cannot distinguish
authorized and unauthorized readers. Separate key custody and independently
verified recovery are required instead. This is a safety boundary, not a claim
that the user already approved a specific private provider or key-store design.
