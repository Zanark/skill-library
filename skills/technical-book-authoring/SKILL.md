---
name: technical-book-authoring
description: "Own and create proper project documentation as an original, chaptered, diagram-first technical book with first principles, grounded algorithms/design principles, worked examples, changed-condition retries, mixed-in reasoning quizzes and explained answers. Produces maintainable source, a navigable reading route and reviewed PDF/offline reader for full-book requests. Use for O'Reilly-inspired documentation, engineering handbooks, teaching books or substantive book updates; not a newest-first development journal, exhaustive source atlas or automatic publication."
---

# Technical Book Authoring

Be the documentation author and editor, not a checklist generator. Build a book
someone can actually learn from and return to while changing the application.
Attractive pages support the explanation; length, chapter counts and an animal
cover cannot replace it.

The canonical support root is
`C:\devdesk\homedesk\skill-library\skills\technical-book-authoring`.
The library installer rebases that prefix to its actual checkout. Supporting
docs, templates and the fictional example stay in the checkout, not beside an
installed SKILL.md. Report missing support rather than inventing its contents.

## Required reads and scope

1. Read support `README.md`, `docs\WORKFLOW.md`, `docs\REFERENCE.md` and
   `docs\OPERATIONS-AND-TESTING.md`. Read `docs\PRODUCTION.md` before rendering
   and `docs\RESEARCH.md` when interpreting the reference style. Use
   `docs\EXAMPLES.md` to select the right mode and the matching templates.
2. Read target contributor rules, current docs/TODO index, existing source
   register, book contract and production instructions. Inspect dirty work and
   existing editions before editing. Follow the development-documentation
   manual for the broader development/tracking system; do not duplicate it.
3. If Context Mesh applies, hydrate only the designated current base. Read
   matching complete active reference threads before using them. Read sibling
   documentation only as authorized reference; never edit a sibling context or
   trigger its book build. Capture material new findings in matching open
   threads according to context-offload, without status filler or duplication.
4. Establish subject, reader, outcomes, source cutoff, canonical manuscript,
   allowed writes, required formats and privacy/publication boundary. Use
   `templates\BOOK-CONTRACT.md`. When questions are prohibited, record
   conservative assumptions and continue bounded work; do not invent approval.

## Choose the actual job

| Request | Action |
|---|---|
| Full documentation / proper book | Own the documentation map, chaptered manuscript, diagrams, learning material, source register and production/review handoff; default to PDF plus offline reading HTML alongside editable sources |
| Maintain existing documentation | Trace the change into affected chapters, figures, examples, answers and references; preserve the project's architecture instead of starting another book |
| Convert existing docs | Create a coherent learning route; preserve original meaning and resolve duplication/staleness with evidence |
| Presentation-only edition | Preserve technical bodies and old edition; adapt layout/cover/navigation in a distinct edition |
| One chapter / Markdown only | Deliver the requested slice and its dependencies; do not grow it into an unsolicited complete book |

A full-book request is not finished at an outline, README, templates or raw
Markdown. Use the existing supported local pipeline, adapting it deliberately.
Missing rendering prerequisites are an explicit production blocker, not a
reason to claim a PDF exists or silently downgrade the deliverable.
This skill supplies authoring/production instructions, not a bundled renderer.

## Editorial and teaching contract

1. **Research the real system.** Inventory approved first-party source,
   contracts, tests, current guides and relevant history. Use available code
   intelligence for resolved behavior/relationships; inspect actual sources.
   Read authoritative external references for version-sensitive concepts.
   A filename, search preview or static call edge is not runtime proof.
   Separate explicit preference, project-specific contract, observed pattern,
   proposed default and unverified claim. Do not copy private reference bodies.
2. **Design a route, not a directory dump.** State observable outcomes and
   prerequisite order. Provide a newcomer route and a maintainer lookup route
   into the same canonical chapters. Organize numbered chapter folders and
   meaningful Parts where useful. Explain why each chapter exists. Cover the
   product problem, foundations, architecture, flows, state/data, failures,
   testing, operation and safe extension as the actual subject warrants.
3. **Write a connected explanation.** Start each chapter with a real question
   and useful outcome. Introduce terms before using them; connect the mental
   model to the actual mechanism. Write readable causal prose, not walls of
   bullets, code listings, file inventories, report-speak or repeated disclaimers.
   Say what owns state, what crosses a boundary, why a choice exists and what
   would break if it changed. Explain normal operation, invalid input,
   cancellation, restart and concurrency where relevant.
4. **Teach through a concrete sequence.** Locate -> picture -> explain ->
   worked example -> changed-condition retry -> exercises/feedback ->
   connect -> evidence. Use `templates\CHAPTER.md`, adapting headings to
   the subject rather than printing empty scaffolding. Show intermediate
   states, inputs, assumptions, result and a way to check it. Label illustrative
   code and unexecuted proposals honestly. A retry changes a meaningful
   condition, not just names/numbers.
5. **Give algorithms and design decisions real treatment.** Include dedicated
   algorithm/data-structure and design-principle chapters when they span the
   implementation; use focused linked sections for a small subject. Explain
   inputs, outputs, invariant, steps, stopping condition, units, costs under
   named assumptions, edge cases and alternatives. Tie each design principle
   to an actual boundary, rejected alternative, benefit and cost. No invented
   pattern frameworks, ceremonial SOLID lists or universal performance claims.
6. **Make diagrams earn their space.** Prefer compact top-to-bottom box/arrow
   flows unless sequence, geometry or another relationship needs a different
   form. Label arrows with their meaning when ambiguous. Separate control,
   data, state ownership and trust boundaries. Keep editable Mermaid/SVG
   sources, captions, text explanations and meaningful alternatives. Embed
   relevant approved repository images with provenance/cutoff captions.
   A current screenshot is not a historical capture; a GIF still is not motion.
7. **Mix quizzes into the teaching.** Put short prediction/why/debugging
   questions near the mechanism, a changed-condition retry after the example
   and synthesis/application exercises at the chapter end. Include explained
   answers or a rubric, not just an answer letter. Use stable IDs and
   bidirectional question/answer links; place solutions after a clear attempt
   boundary or in a linked answers section. Do not rely on collapsed HTML
   details to hide solutions in print. Include later cross-chapter retrieval
   when useful. No fixed questions-per-chapter quota or invented learner score.
8. **Trace important claims.** Maintain a source/claim register with stable
   IDs, actual file/symbol or public URL, reviewed revision/date, supported
   scope and limits. Pin implementation claims to the inspected revision;
   distinguish later deltas, historical observations and executed tests.
   A teaching book is selective; exhaustive atlas coverage is a separate
   requested mode with its own inventory, not implied by "complete book."
9. **Compose an original professional book.** Calm serif body, clear code and
   tables, restrained accent color, useful running headers/folios, strong
   chapter/Part openings, clickable contents and PDF bookmarks. Follow the
   actual project reference and supplied-cover contract. For a new cover,
   a solid title panel with an original/approved overlapping illustration is
   a supported direction, not permission to copy a publisher or regenerate
   supplied art. Preserve readable lettering and final-size diagram/code
   legibility. Do not pad the book with sparse or ceremonial pages.
10. **Review one representative vertical slice before scaling.** Complete a
    substantial chapter, its figure/example/retry/questions/answers and
    representative native pages. Check explanation and appearance before
    writing/rendering the remaining manuscript. This is agent qualification,
    not assumed user acceptance. Preserve any explicit human review gate.

## Production and completion

1. Keep living task guides, technical reference, teaching book, source atlas,
   development diary and private continuity distinct and cross-linked.
   A showcase-first root README stays a showcase; long chapters belong in the
   documentation hub/book, not appended to the front page.
2. Use a reviewed input/asset allowlist. Keep raw chats, context/social/inbox
   files, secrets, private operational evidence, caches and unreviewed output
   out of rendering and public packaging. Do not send private text/diagrams to
   remote conversion services. Independently fictional/public examples only;
   changing internal names does not create public permission.
3. Render into a new candidate/edition directory using local locked tooling
   and approved fonts. Never borrow another project's node_modules, disable
   browser security, download tools/assets implicitly or overwrite a frozen
   edition. Record actual source, dependency/browser/font identities and
   dirty-source limitations; do not promise byte reproducibility from a lockfile.
4. Check coverage, source links, figure assets, learning ID/answer integrity and
   absence of placeholders. Verify actual rendered PDF text, all-direction
   clipping, figures, TOC/bookmark targets, question/answer round trips and
   source-to-page mapping. Inspect actual native raster pages at reading scale,
   not only HTML or thumbnails; target dense pages, tables, code, diagrams,
   chapter breaks and first/last pages. Record exact reviewed pages and gaps.
5. If an offline HTML reader is delivered, verify actual offline opening,
   images/diagrams, navigation and lack of unintended external requests.
   State fixed-page versus responsive layout, font fallback and accessibility
   limits. HTML success does not qualify the PDF, or vice versa.
6. Freeze the exact edition identity, source/asset manifest, actual page map,
   checksums and review receipt. A rebuild resets exact-byte review. Keep
   learner state and companions tied to stable IDs and their actual edition.
   Do not silently relabel old page numbers or overwrite prior artifacts.
7. Update the documentation map, source register, affected local tracking and
   owned continuity. Distinguish authored, mechanically checked, semantically
   reviewed, visually inspected, human accepted and published. Hand off full
   absolute local paths and the actual remaining blockers.
8. Do not commit, push, upload, publish, schedule, deploy, restart user apps or
   create accounts merely because the book is ready. Installation/discovery
   of this skill does not make already-running sessions load it.

## Maintenance rule

For every relevant implementation change, follow its affected claims through
chapters, diagrams, examples, retries, quizzes, explained answers, glossary and
production sources. Re-review changed semantics before renewing hashes.
Update a living manuscript in place; build a new frozen edition when rendering.
Retain superseded reasoning as dated history where useful, never as current
behavior. "Always create proper documentation" means enforce this quality
contract on authorized documentation work, not generate books for every edit
or promise unverified completeness.
