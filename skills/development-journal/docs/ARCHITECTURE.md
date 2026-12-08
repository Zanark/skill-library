# Architecture

The agent is the evidence-grounded editor. The renderer is a deterministic-layout
tool, not a historian or a language model. It cannot infer truth, missing dates,
which parts matter, rights or exhaustive coverage.

```text
Explicitly selected sources
          |
          v
Human/agent editorial review -> manuscript + section coverage ledger
          |
          v
Validate -> freeze bytes -> new edition -> ReportLab PDF + plain text
          |
          v
Native audit -> actual page review -> separate review receipt
          |
          v
Local handoff (human acceptance and publication remain separate)
```

`scripts\render_journal.py` validates input, normalizes honest date precision,
sorts entries, embeds bundled fonts, escapes prose and uses Platypus flowables.
Each entry starts on a new page and may continue. Timeline paragraphs link to
stable named page destinations. The PDF has no ordinary TOC or source index.
The edition snapshots source/manuscript/renderer bytes before PDF production.
PDF bytes include creation metadata; identical source does not promise identical
PDF hashes across builds. The manifest identifies the actual produced bytes.

`scripts\audit_journal.py` uses PyMuPDF to verify hashes, per-entry native text,
page bounds and exact destination pages, including ReportLab /Fit destinations
that MuPDF exposes as LINK_NAMED with a one-based numeric page string. It rejects
external/unresolved links, not all named links indiscriminately.

There are no subprocesses, shell evaluation, model calls, raw-chat ingestion,
remote images, tracking scripts or network fetches in the renderer/auditor.
The manuscript explicitly controls which source files are frozen. Validated
containment and credential-name exclusions reduce accidental ingestion; they
are not a hostile-code sandbox or a semantic privacy scanner.

Rendering never edits a source journal. A later source change cannot alter the
snapshot; a new edition deliberately incorporates later work. Failed builds
leave an incomplete review marker without a ready manifest. The caller must
inspect an incomplete directory and choose a new destination, never overwrite
or silently delete the failed evidence.

HTML is not the PDF source; PDF works offline, including internal navigation.
The plain-text companion provides another reading surface but does not establish
PDF accessibility conformance. Tagged reading order, PDF/UA, native image alt
semantics and human screen-reader qualification are outside this renderer.
