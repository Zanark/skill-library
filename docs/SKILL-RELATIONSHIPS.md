# Skill Relationships

## System map

```mermaid
flowchart TD
    User[User request]

    subgraph Planning
        ADO[ado-workplan]
        DAY[dayplan]
        DAY --> ADO
    end

    subgraph Continuity
        OFF[context-offload]
        MESH[context-mesh]
        OFF -->|per-base state| MESH
        MESH -->|startup digest and related contexts| OFF
    end

    subgraph Knowledge
        CAREER[career-forensics]
        DOCS[documentation-mesh]
        MANUAL[development-documentation-manual]
        JOURNAL[development-journal]
        BOOK[technical-book-authoring]
    end

    subgraph Production
        CLIP[clipfarm-leetcode]
        SPEAK[speak]
        VERONA[verona skill copy]
    end

    subgraph StorageReview
        HEAT[folder-heatmap]
        RETIRE[repository-retirement]
    end

    subgraph Research
        NSE[nse-advisor]
    end

    User --> ADO
    User --> DRI
    User --> DAY
    User --> CAREER
    User --> CLIP
    User --> SPEAK
    User --> VERONA
    User --> HEAT
    User --> RETIRE
    User --> DOCS
    User --> MANUAL
    User --> JOURNAL
    User --> BOOK
    User --> NSE

    OFF -. continuity for registered bases .-> CLIP
    MESH -. portfolio discovery .-> CLIP
    OFF -. continuity for registered bases .-> CAREER
    DOCS -. documents Markdown collections .-> OFF
    DOCS -. documents Markdown collections .-> CAREER
    MANUAL -. authored practices, not runtime ownership .-> DOCS
    MANUAL -. development and evidence patterns .-> CLIP
    MANUAL -. evidence and edition practices .-> JOURNAL
    OFF -. explicitly selected journal evidence .-> JOURNAL
    MANUAL -. broader development and evidence contracts .-> BOOK
    MESH -. authorized reference discovery .-> BOOK
    OFF -. reviewed continuity derivative, not raw export .-> RETIRE
    HEAT -. optional size exploration, not clearance .-> RETIRE
```

## Routing relationships

### Planning family

The documented planning skills have deliberately different scopes:

- `ado-workplan` owns sprint work and excludes IcM/DRI scheduling.
- `dayplan` is the explicit composition layer and gives active incidents priority over sprint work.

The separately installed DRI-only skill is intentionally not archived in this library.

### Context family

`context-offload` is the writable per-base persistence protocol. `context-mesh` is the read-mostly portfolio index above those stores. The ownership boundary is central:

- a base writes only its own `.agent-context`;
- the mesh generator reads all stores and writes only generated mesh output;
- related sibling contexts are references, not writable extensions of the current base.

### ClipFarm integration

`clipfarm-leetcode` explicitly depends on registered-base continuity. It reads ClipFarm context at the beginning of work and only updates ClipFarm's own store when ClipFarm is the current base. This makes the context skills operational dependencies rather than optional documentation.

The [current ClipFarm family](CLIPFARM-SKILLS.md) has 21 copied entries:
two core routers, 16 layout/study/review procedures, two cinematic review
modes and one export-maintenance skill. These share a compatible ClipFarm checkout; the 20 additional
entries are not backed by a silently upgraded bundled application.

The installer offers a 21-entry default and accepts an explicit
`--clipfarm-root` for the complete 41-definition inventory with a compatible checkout.
Cleanup is skipped when the checkout lacks its command or docs. The installer validates/rebases
references but does not modify that checkout or grant context-store ownership.
Full cinematic review and early draft have different evidence gates; their
common full-song rule does not turn them into two additional video formats.
See [the complete family index](../skills/CLIPFARM.md).

### Local Market Tea launch

`open-market-tea` is an instruction-only router to the separately prepared
Market Tea checkout, not a bundled server or replacement AI adapter. It reuses
the application's Copilot helper, existing profile/cache/archive and finite
allowance; it never invokes the parked native-model launcher. Localhost reader,
API transport, completed narrative and remaining spending are independent
checks. Browser-only Pages and new frozen-edition preparation are different tasks.

`sync-market-tea` reuses that launcher only when asked to open the reader. Its
separate preflight reads the live Pages RSS Brief and compares it with the
existing local API. Sync publishes only digest-reviewed matches through the
Market Tea repository. Matching is not publication approval.

`audit-market-tea-stocks` reads the existing editions and optionally checks a
specific existing gallery. It does not publish prepared explanations or update
the matcher. `export-market-tea-instagram` uses the application's card exporter
against the existing API. It needs the separate uploader template only for an
explicitly requested Feed ZIP; exporting does not stage content on Instagram.
`instagram-feed-uploader` accepts version 2 Feed deliveries from any producer,
not just Market Tea. Its standalone checkout is separate from the library.
Packaging never starts a browser action; explicit staging and publishing are
separate commands.

### Documentation Mesh distinction

`repository-retirement` owns end-of-project preservation decisions and independent
restore gates. Its metadata-only helper is not a content classifier or deletion
executor. It may author public-safe derivatives without changing the live context
store; Context Offload still owns that store, and Context Mesh does not authorize
private publication. Folder Heatmap supplies optional size exploration, not
recovery proof. Independent key custody never becomes an in-repo hidden secret.

`technical-book-authoring` owns chaptered technical explanation and its teaching/
production contract: diagrams, real algorithm/design decisions, worked retries,
quizzes and explained answers. It uses the broader manual, target source and
authorized reference discovery; it supplies no universal renderer or private
manuscript. Full books need actual reviewed PDF/reader production.

`animated-architecture-diagrams` makes an editable SVG figure and a separate
interactive/animated reading route from one reviewed JSON model. A book can
embed the static SVG with a caption and link to that local edition. A diagram
is a teaching aid, not a substitute for the book, story journal, live source
verification or evidence that the depicted system was deployed.

`development-journal` is the story-first diary/PDF producer, not a technical-book
generator, continuity store or documentation indexer. It may read explicitly
authorized JOURNAL evidence without owning sibling context stores. Detailed
capability/evidence checklists remain outside the narrative. Its local output
is suitable source material for later video scripting, not automatic publication.

`documentation-mesh` and `context-mesh` are separate systems:

- Context Mesh models sessions, personas, memories, and artifact provenance across work bases.
- Documentation Mesh models Markdown/MDX documents, links, entities, health, Git provenance, and offline documentation navigation.

They share evidence-first graph principles, but they have different source models, output locations, and write boundaries.

### Copilot Speak

`speak` is a thin routing skill over the Copilot Speak plugin. The skill decides when and how text should be spoken; the plugin's MCP server owns tool discovery, Windows SAPI invocation, voice enumeration, and error responses.

### Living development and documentation manual

`development-documentation-manual` is a repository-authored synthesis and template
set, not another indexing or production engine. It explains how TODOs, journals,
books, source atlases, evidence, visual/media artifacts, reports and releases fit
together. `context-offload` still owns continuity; `context-mesh` owns portfolio
discovery; `documentation-mesh` owns its runtime; dedicated domain skills retain
their actual execution procedures. Local contracts override proposed defaults.

The explicit Version 2.0 owner requirement makes technical-book-authoring and
development-journal mandatory companions for every development project.
The first owns the teaching book; the second owns its separate causal diary/PDF.
The manual coordinates checkpoint maintenance, edition review and honest gap
reporting, not a duplicate renderer or automatic migration of other projects.

New source-backed techniques can enrich the manual through its evolution
procedure. This does not authorize rewriting sibling stores, copying private
sources or turning a historical project constraint into a universal requirement.

### Local storage review

`folder-heatmap` is independent of the context and documentation graph engines.
It scans metadata under an explicitly selected root and writes an offline
treemap, JSON and CSV outside that root. It does not read file contents, identify
duplicates or delete files. Its logical totals count hard-linked paths
separately; neither a large tile nor a source push proves recoverable disk space.

### Verona skill copy

`verona` routes explicitly opted-in speech through a separate local speaking-face
application, rather than the Speak MCP runtime. Its README documents the
external application prerequisite and session-owned head/shared-manager rules.
The copy is not part of the bulk installer, and neither voice skill authorizes
activating the other or changing another session's runtime.

### Independent domain skills

`career-forensics` and `nse-advisor` do not route into the planning or media families. Their common requirement is evidence freshness:

- Career Forensics distinguishes artifact evidence, inference, and user recall.
- NSE Advisor requires current market data to support current-price recommendations and must identify stale data.

### Separate Valet Actions experiment

`onboard-garment-action` is an explicitly selected alternative execution route,
not a revision of `add-wardrobe-garment`. It consumes reviewed public-safe
requests in the website's existing Actions implementation and relies on the
website's fashion-scoring/contributor contracts. It does not import the runtime
or authorize editing the old skill. Changes to package schema, recipe
construction, qualification, frozen-source publisher or direct Pages workflow
require reviewing the new skill/runbook and source-contract fingerprints.
Instruction publication and website deployment remain separate.

## Change-impact matrix

| Change | Review these skills |
|---|---|
| Workday hours, IST rules, weekend behavior | `ado-workplan`, `dayplan` |
| Shared schedule box layout or link formatting | `ado-workplan`, `dayplan` |
| IcM state/severity classification | `dayplan` |
| ADO status or note reconciliation | `ado-workplan`, `dayplan` |
| `.agent-context` schema or persona rules | `context-offload`, `context-mesh`, `clipfarm-leetcode` |
| Context freshness threshold | `context-offload`, `context-mesh` |
| Artifact provenance/evidence confidence | `context-mesh`, `documentation-mesh` |
| ClipFarm publishing/gallery schema | `clipfarm-leetcode` |
| Career report schema or score movement | `career-forensics` |
| Market-data or allocation rules | `nse-advisor` |
| Spoken-text routing or TTS defaults | `speak` and the Copilot Speak MCP implementation |
| Speaking-face opt-in, head ownership or runtime prerequisites | `verona` copy and its separately maintained application |
| Directory scan coverage, logical size semantics or report schema | `folder-heatmap` and its synthetic scanner/browser tests |
| Shared TODO/journal/evidence templates or documentation technique | `development-documentation-manual` and affected local contracts |
| Manual source scope, new mode, counterexample or supersession | Manual, source register, case studies, templates and evolution log |
