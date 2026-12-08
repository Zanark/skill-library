# Development Journal

A diary of how an application became what it is: the request, the shortcut that
failed, the correction and what could actually be done by the end of that day.
Newest entries come first. A clickable timeline replaces a conventional index.
The narrative is meant to be enjoyed as a proper project story and later used
as material for a YouTube script: connected scenes, real obstacles, discoveries
and earned progress, not a narrated checklist. No invented drama or dialogue.

The skill includes an authored-input PDF renderer, native PDF auditor, fictional
example and focused tests. It does **not** export chats, invent missing history,
publish private context or substitute a technical manual for a diary.

## Read and use

- [Workflow](docs/WORKFLOW.md): sources, authorship, narrative and editions.
- [Reference](docs/REFERENCE.md): complete manuscript fields and output contract.
- [Architecture](docs/ARCHITECTURE.md): evidence/editor/render/review boundaries.
- [Examples](docs/EXAMPLES.md): exact runnable fictional demonstration.
- [Operations and testing](docs/OPERATIONS-AND-TESTING.md): environment, QA and recovery.
- [Research](docs/RESEARCH.md): authoritative sources and design rationale.
- [Agent instructions](SKILL.md): discoverable entry point.

The example's **Seedling** notebook and every event are independently fictional.
They show a save button that falsely suggested persistence, the failed approach
and a later limited successful close/reopen check. No real user history is
bundled. Generate the example to inspect actual PDF typography/navigation.

![Cover, clickable timeline and latest diary entry](assets/journal-preview.png)

*Actual rasterized pages1-3 of the fictional demo: a quiet notebook cover,
date/time navigation and uninterrupted story prose. This is generated example
output, not a screenshot or history of a real application.*

## Installation boundary

The library installer copies and rebases `SKILL.md`; support files remain in the
clone. Python dependencies are explicit, not installed by discovering the skill.
ReportLab is pinned in `requirements.txt`; the optional native auditor adds
PyMuPDF through `requirements-qa.txt`. Use a project-owned venv, not Verona's or
another app's runtime. Generated `output` editions are Git-ignored.

Both real source snapshots and the evidence manifest can contain private paths,
requests and history. Local generation is not permission to commit or share
them. Public-facing publication requires a separate content/rights review.
