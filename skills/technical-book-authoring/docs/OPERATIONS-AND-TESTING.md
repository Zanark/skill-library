# Operations, validation and recovery

## Package operation

This package contains Markdown, templates, JSON and an original SVG. It installs
no renderer, runtime, scheduler, agent or network service. The ordinary library
installer copies/rebases SKILL.md; the checkout remains the support root.
Do not reinstall every skill to add or test this single entry.

Before installing, inspect an existing same-name destination. A differing
installation is a conflict, not permission to replace it. Use the current
documented CLI mechanism, then compare source/installed bytes and enabled
personal discovery. Do not restart other hosts or promise automatic adoption.

## Maintaining this package

From the library root, after updating the exact SKILL.md hash in
`source-inventory.json` and affected catalogues:

```powershell
.\scripts\Validate-SkillLibrary.ps1
python .\scripts\verify_portable_payload.py --build
python .\scripts\verify_portable_payload.py
```

These are registration/file-link/identity/payload checks, not semantic book
qualification. Do not run unrelated application or media suites for prose-only
changes. No new dependencies are required for these package instructions.
Preserve existing dirty work and exclude ignored private inputs.

For sample maintenance, check the exact Python code block/trace with a local
isolated execution, verify all question/answer links in both directions and
inspect the SVG itself. This verifies the specimen, not a deployed control
system. The sample intentionally has no claimed PDF/HTML edition.

## Applying the skill to a book

| Layer | Required evidence |
|---|---|
| Scope | Outcomes, corpus, cutoff, allowed writes/formats and exclusions |
| Editorial | Mechanisms, assumptions, failure reasoning, original readable prose |
| Learning | Each material outcome taught/practised; retries transfer; answers explain |
| Source | Actual reviewed evidence supports claims at stated revision/scope |
| Structure | Ordered inclusions, links, IDs, images, glossary, coverage and no placeholders |
| Production | Actual local pipeline succeeds with recorded prerequisites/toolchain |
| Native PDF | Real text/geometry/figures/navigation/page-map checks |
| Visual | Actual pages inspected, exact artifact/pages/limits recorded |
| Reader | Actual offline artifact and navigation exercised independently |
| Acceptance | Explicit human response, or pending/not requested |
| Publication | Separately authorized actual remote/packaged result, or not performed |

Use [Production](PRODUCTION.md) for precise checks and
[the review template](../templates/REVIEW.md) to record them.
Never collapse these rows into one green "verified" badge.

## Recovery

- **Missing support checkout:** report exact path; restore/rebind deliberately.
- **Unclear/unsupported behavior:** narrow the claim or mark a gap; do not invent.
- **Reference differs from local contract:** preserve target contract and explain
  the scoped exception; never normalize it silently.
- **Learning gap:** fix the explanation/example/feedback, not question counts.
- **Missing renderer/dependencies:** report production blocker; continue permitted
  manuscript work. Install/restore only within actual authority.
- **Overflow/missing figure:** repair source/layout and rebuild; do not hide the
  problem by weakening checks or accepting unreadably tiny text.
- **Changed PDF:** renew exact native/visual receipts; retain older edition.
- **Disclosure/rights uncertainty:** exclude or retain private, seek required
  approval outside this procedure; scans do not grant rights clearance.
- **Concurrent edit:** re-read and reconcile intended owned changes; do not revert
  another session's manuscript or overwrite its edition.

No check here authorizes commit/push, cloud conversion, public release, device
experiments or changes to a user's running application.
