# ClipFarm skills and checkout requirements

The [complete ClipFarm family](../skills/CLIPFARM.md) includes two core
entry points, 16 layout/study/review skills, two cinematic music workflows
and one export-maintenance skill.
Every folder has a normative `SKILL.md`, operator README and substantive runbook.
Applicable examples and the generic lyric-clock helper are included.

## Current-checkout requirement

The library's older bundled ClipFarm implementation is retained unchanged.
It is not a grading-capable/current all-features runtime. This publication
copies skills/documentation/helper support, **not additional private application
code**, source recordings, transcripts, fonts, models, production ledgers or context.

Use an explicitly selected current ClipFarm checkout for the complete family:

```powershell
python .\scripts\install_skill_library.py --clipfarm-root "D:\Work\ClipFarm"
```

Replace the example with the actual permitted checkout. The installer checks
current application/support entry paths, binds the compatible definitions to it
and installs the other library entries normally. It does not modify that
checkout, its environment, data, running app, permissions or authentication.
Source access and the checkout's dependency setup are separate prerequisites;
the private upstream is not downloaded automatically.

Without `--clipfarm-root`, the 20-entry default bulk installation stays
available. Its historical editorial runtime remains a limited baseline and
the 20 additional checkout-dependent entries are explicitly reported as skipped.
With a fully compatible root, 40 inventory-listed definitions are installed:
20 default entries plus 20 checkout-dependent ClipFarm entries. Verona remains
a separate additional skill copy.

To install [cleanup](../skills/clipfarm-clean-old-exports/README.md), the
checkout must have the cleanup CLI module and its support documents. Missing
support is reported under `skippedSkillsMissingClipFarmSupport`; the other
compatible entries still install. The installer does not execute cleanup.

`--runtime-root` still controls the other bundled runtime copies.
`--skills-directory` selects the skill destination. Existing differing skills
fail unless the normal explicit backup-and-replace option is chosen.
Dependency restore is opt-in. With an external ClipFarm root, the library
installer never installs or changes dependencies inside that checkout; use its
own documented setup separately.

## Source identity and documentation

The original 20 definitions are from `Zanark/ClipFarm` at
`80abfbbd20cf50b86f02cba4e8069dda73fbb19a`. It is private; source access is
not supplied by this public repository.
[The source manifest](clipfarm-source-manifest.json) records the source commit/
tree, original file hashes, published hashes and explicit documentation transforms.
All20normative skill snapshots are byte-identical to that committed source.
Checksums detect change; independent source retrieval still requires access.

The cleanup skill is separate: its exact normative definition is hash-bound
in the [source inventory](../source-inventory.json) as a working-tree snapshot
based on `51d8338504de366c53ff4acec822da4e281320e1`. The base commit does not
contain the new command. The new implementation was not copied here or
published to the private upstream as part of this mirror.

Public runbooks may omit introductory personal production-history sections and
private receipt paths. Their procedural content remains tied to the normative
skill, current compatible checkout and new permitted inputs. They do not bundle
historical media or certify past/new movies. The original earlier editorial
snapshot is preserved under the core skill's history folder; its older five-page
explanatory edition is clearly labelled historical.

The additional entries use the documented `runbook` documentation profile:
README, normative skill and substantive runbook, with shared detailed contracts.
This avoids generating five duplicate pointer pages per entry; the same purpose,
inputs, routing, execution, evidence, recovery and privacy coverage is required.

## Runtime and review boundaries

- Coding/design/complete-solve routes use real ClipFarm CLI stages.
- Native grading and A/B routes use the actual grading engine and its
  session/version/approval rules, not a second filter pipeline.
- Custom teaching/podcast/vinyl/cinematic routes require new request-local
  compositor/timeline authoring. They are not automatic scene generators.
- Full cinematic mode reviews all lyric occurrences/window progress,
  scenes/actions/joins and encoded clocks with recognition limits disclosed.
- Cinematic draft is a clearly marked full-song idea/proxy with sampled checks;
  it does not inherit full-review, user-approval or upload-ready flags.
- Export cleanup previews verified seven-day-old deliveries, reports only to
  the console and requires explicit apply with a matching plan ID.

Both cinematic routes keep the entire song unless an excerpt is explicitly
requested. Gallery UI QA and actual video lyric/cover review are distinct.
Neither installation nor a source snapshot supplies creative approval, rights,
direct listening, a calibrated display or platform upload permission.

## Verification and maintenance

Use the library validator, focused installation/reference tests and the public
payload catalogue. Test installation in isolated destinations, not over live
personal skills or a user's running media app. Do not execute a historical
producer to test an instruction copy.

Refresh normative snapshots only from an explicitly approved canonical version,
record exact hashes and reconcile current versus historical explanations.
Preserve unrelated work and private context. Do not rebuild or stage checksum
metadata from another author's uncommitted runtime bytes.
