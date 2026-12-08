# Production: manuscript to a reviewed book

## Select, do not assume, a renderer

Inspect the target's actual build contract before running it. Prefer its
supported local Markdown/HTML-to-PDF workflow, locked dependencies and browser.
A documentation-site build is not necessarily a PDF build. An application
build may delete distribution output or deploy; permission to document does
not authorize those side effects.

For a project with no pipeline, select the smallest supported local route that
can preserve content, render figures and produce real navigation. Document the
choice and explicit prerequisites before implementation. This package deliberately
does not ship BowserBOY's guarded edition-specific Paged.js adapter as a universal
engine, nor prescribe its absolute paths or historical dependency versions.

Restore dependencies only when needed or manifests change. Keep tooling local,
with its own manifest/lockfile if new tooling is warranted. Do not borrow
node_modules from a sibling, disable Chromium security, implicitly download a
browser/font/model, or move private content through a public renderer.
Missing prerequisites block production, not independent writing/research.

## Candidate assembly

1. Freeze an explicit ordered manuscript/asset inclusion list at the reviewed
   source cutoff. Exclude private contexts, chats, inboxes, secrets, caches and
   arbitrary workspace output. Validate paths and symlink/reparse boundaries
   in any code introduced for assembly.
2. Resolve images relative to the owning source file; preserve editable figures.
   Strip authoring-only front matter. Escape prose appropriately; do not evaluate
   directives or embed unreviewed scripts. Verify code/math survives conversion.
3. Build a new candidate, not an old edition path. Preserve canonical technical
   bodies during a presentation-only redesign. Bind generated source mappings
   to the exact candidate inputs.
4. Render diagrams locally, paginate with actual fonts/browser, then print the
   actual paginated result. Record real page count rather than estimating from
   HTML heights. Keep the output offline when that is the declared contract.
5. Create the page concordance from native output/stable destinations, not
   guessed chapter start pages. Generated source and output identities must
   agree before moving the candidate into a frozen edition.

## Layout and native-PDF gates

Check the full manuscript for missing/duplicate IDs, required inclusions,
unmatched questions/answers, missing figures, fence damage, unresolved
placeholders and stale claims. This is mechanical triage plus editorial work.

Browser layout inspection checks overflow in **all directions**, actual diagram
labels, tables, code and image fit at final page scale. It cannot alone prove
what survived printing. Inspect the PDF independently:

- Actual page geometry/count, blank or textless pages and declared exceptions.
- Searchable text coverage, reading continuity, lost paragraphs/glyphs, code
  tokens and unintended printed front matter or HTML.
- Text/image/vector bounds at all four edges, allowing only deliberate bleed
  and known running furniture; no blanket exclusion of hard cases.
- Internal TOC/chapter/bookmark destinations, correct question/answer targets
  and return links, not just nonzero link counts.
- Expected figures/images and readable labels at final scale, not just presence.
- Chapter running titles/folios, first/last pages and section breaks.
- Metadata, outlines, comments, attachments and hidden strings for privacy.

PDF libraries can report `/Fit` destinations as named links with numeric page
strings instead of ordinary direct links. Resolve actual target semantics and
indexing rather than rejecting all such links or accepting them unchecked.
Exclude only known running-margin regions when reconstructing body text across
pages; keep all spans subject to geometry checks.

No PDF text extractor alone proves reading order, meaningful alt text, accurate
equations, accessibility or no visual collision. Do not claim PDF/UA, printer
prepress or universal platform compatibility without their separate checks.

## Actual visual review

Render the candidate's actual native pages to images. Use labelled contact
sheets for broad review, then examine representative/dense/risky pages at
reading scale. Include cover, contents, chapter opener, prose, code/table,
diagram, worked example, retry/answers and final pages. Add pages changed by
layout fixes. Record exact pages, scale, findings and unreviewed remainder.

Check explanation/figure adjacency, caption association, line length, contrast,
small labels, code wrapping, confusing headers, isolated headings, empty space
and page breaks that expose solutions before an attempt. Do not describe a
six-page sample or thumbnail sheet as proofreading the whole book.

Fix source/layout root causes, rebuild and renew the relevant checks. Any
changed output bytes require a fresh exact-artifact receipt. A cover-only update
needs comparison if claiming the interior stayed unchanged.

## Offline HTML and delivery

Open the actual reader with network disabled/blocking in a disposable browser
context; verify figures, images, fonts/fallback, contents, question/answer links
and absence of unintended requests. Record fixed-page versus responsive layout
and any required scripts. Do not label a live site an offline reader.
System-font fallback and embedded-PDF fonts have different portability.

Freeze manuscript/asset manifests, renderer/toolchain identity, actual PDF
page map, checksums and a [review receipt](../templates/REVIEW.md).
Review records start pending; automation must not manufacture visual acceptance.
Keep publication candidates separate from private intermediate captures.

Supply only the reviewed delivery allowlist. A local `published` directory does
not mean remote publication occurred. An offline reader is not a deployed site.
Never put an entire workspace, raw captures or private continuity into a release
because a book folder was selected. Retain compact evidence and explain any
authorized raw-capture pruning; do not claim pruned materials remain reproducible.
