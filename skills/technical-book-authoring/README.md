# Technical Book Authoring

A documentation owner that writes and maintains a **real engineering book**:
readable chapters, purposeful diagrams, first principles, worked examples,
changed-condition retries, quizzes mixed into the teaching and explained
answers. The reference is the user's preferred BowserBOY/BookMaker approach,
not "a long PDF with a publisher-looking cover."

The executable entry is [SKILL.md](SKILL.md). This package is an original
authoring/production procedure with templates and a complete fictional sample
chapter. It is not a new rendering engine or a copy of BowserBOY's book.

## What it produces when invoked for a full book

- A documentation map preserving task guides, reference and the book's roles.
- A prerequisite-aware reading route with numbered chapter folders and stable IDs.
- Source-backed prose, actual architecture/flows, failures, grounded algorithms
  and design decisions, captioned figures and meaningful learning activities.
- Editable manuscript/assets, locally rendered PDF and offline HTML reader,
  exact edition/source/page manifests and an honest review receipt.

Existing supported project production tooling is preferred. Missing tools are
a visible production blocker, not permission to call Markdown a finished PDF.
A chapter-only or Markdown-only request remains that smaller task. There is
no mandatory page count, chapter count or number of quiz questions.

## Read and use

| Resource | Purpose |
|---|---|
| [Workflow](docs/WORKFLOW.md) | Intake through research, writing, review and maintenance |
| [Reference](docs/REFERENCE.md) | Chapter, assessment, source and style contracts |
| [Production](docs/PRODUCTION.md) | Local pipeline selection, PDF/reader checks and edition preservation |
| [Architecture](docs/ARCHITECTURE.md) | Artifact ownership and neighboring-skill boundaries |
| [Examples](docs/EXAMPLES.md) | Full-book, update, conversion and presentation routes |
| [Operations and testing](docs/OPERATIONS-AND-TESTING.md) | Exact qualification and failure recovery |
| [Research](docs/RESEARCH.md) | Actual BowserBOY/BookMaker observations, learning references and limits |
| [Book contract](templates/BOOK-CONTRACT.md) | Scope, reader routes, coverage and source policy |
| [Chapter template](templates/CHAPTER.md) | Mechanism, example, retry and linked explained answers |
| [Review receipt](templates/REVIEW.md) | Separate semantic, native, visual, acceptance and publication status |
| [Edition record](templates/edition.example.json) | Small explicit source/asset/output/review identity model |
| [Original example](examples/README.md) | A spotlight-control chapter demonstrating the learning contract |

Example requests:

> Document this application as a proper technical book. Follow
> technical-book-authoring, teach the first principles and actual mechanisms,
> and include diagrams, worked examples, retries, quizzes and explained answers.

> Update the chapters and learning material affected by the new recovery flow.
> Preserve the existing edition and render a separately identified new one.

> Give the approved manuscript a professional book layout without rewriting its
> technical bodies. Keep the prior edition and companion page references intact.

## Installation and support

On the author's Windows machine, the canonical support root is
`C:\devdesk\homedesk\skill-library\skills\technical-book-authoring`.
Its personal entry is
`C:\Users\mishrad\.copilot\skills\technical-book-authoring\SKILL.md`.
The standard library installer rebases the checkout prefix for another clone;
support files stay in that clone. No dependency installation is needed to read
this skill. A target project's renderer has its own explicit prerequisites.

Use the current build's documented Copilot skill installation mechanism and
verify exact installed bytes and personal discovery. Do not overwrite a
differing existing installation silently. Discovery is not proof every
already-open Agency session reloaded it; remote hosts also need real access
to the checkout. No watcher, synchronization service or renderer is installed.

## Related, but deliberately different

[The development/documentation manual](../development-documentation-manual/README.md)
owns the wider workflow and tracking conventions.
[Development Journal](../development-journal/README.md) produces a newest-first
story diary for reading and later video scripting, not this prerequisite-ordered
book. [Documentation Mesh](../documentation-mesh/README.md) indexes and relates
documentation; it does not supply the teaching prose. Context Mesh/offload
provide authorized reference discovery and continuity, not public manuscript input.

This package does not rebuild or modify BowserBOY, establish rights to supplied
artwork, certify accessibility, publish a book or claim that its future readers
have learned anything merely because questions exist.
