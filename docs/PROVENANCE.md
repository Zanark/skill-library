# Provenance and Scope Decisions

## Objective

This repository documents skills created in the user's own workstreams without misattributing separately maintained team, vendor, or bundled content.

## Discovery method

The inventory was assembled from locally verifiable skill roots:

1. `C:\Users\mishrad\.copilot\skills`
2. `C:\devdesk\tools\copilot\skills`
3. `C:\devdesk\Copilot\CopilotSessions\documentation-mesh-plugin\skills`
4. `C:\devdesk\BCDR\BCDR-Skills\skills`
5. `C:\devdesk\Copilot\CopilotSessions\AzRel-CopilotSkillsLibrary\.github\skills`
6. installed Agency and Azure skill roots

Repository history, plugin metadata, junction targets, and local source files were inspected to establish authorship and ownership.

## Inclusion decision

The original nine archived skills are tied to personal or directly authored
project workstreams. The table retains those original decisions and directly
authored additions; current installation totals are maintained in the root
README and source inventory rather than inferred from this historical table.

| Skill | Canonical source at inventory time | Basis |
|---|---|---|
| `onboard-garment-action` | `skills\onboard-garment-action\SKILL.md` in this repository | December21 explicit commission for a separate Valet Actions experiment; original instruction/runbook, measured working-tree implementation fingerprints and website project mirror; no old-skill edits, website runtime, private reference or outcome claims |
| `ado-workplan` | `C:\devdesk\tools\copilot\skills\ado-workplan\SKILL.md` | Personal WorkDesk planning workflow |
| `career-forensics` | `C:\Users\mishrad\.copilot\skills\career-forensics\SKILL.md` | Personal persistent career operating system |
| `clipfarm-leetcode` | `C:\Users\mishrad\.copilot\skills\clipfarm-leetcode\SKILL.md` | Personal ClipFarm editorial workflow |
| `context-mesh` | `C:\Users\mishrad\.copilot\skills\context-mesh\SKILL.md` | Personal cross-session context system |
| `context-offload` | `C:\Users\mishrad\.copilot\skills\context-offload\SKILL.md` | Personal context and persona continuity protocol |
| `repository-retirement` | `skills\repository-retirement\SKILL.md` in this repository | December8 commissioned recovery-first retirement procedure, original metadata-only helper, detailed docs and templates; no private exports, invented crypto or same-repo hidden-key scheme |
| `dayplan` | `C:\devdesk\tools\copilot\skills\dayplan\SKILL.md` | Personal combined workday planner |
| `development-documentation-manual` | `skills\development-documentation-manual\SKILL.md` in this repository | Newly authored living manual, requested explicitly; source-scoped synthesis rather than an external skill snapshot |
| `development-journal` | `skills\development-journal\SKILL.md` in this repository | December8 commissioned story-first diary PDF workflow, original renderer/auditor and independently fictional example; researched references are attributed, private project journals are not bundled |
| `technical-book-authoring` | `skills\technical-book-authoring\SKILL.md` in this repository | December8 commissioned original documentation/bookmaking procedure researched from actual BowserBOY/BookMaker references and official learning guidance; templates/fictional specimen, no copied private manuscripts or publisher artwork |
| `animated-architecture-diagrams` | `skills\animated-architecture-diagrams\SKILL.md` in this repository | Original diagram renderer, instructions and independent fictional models. The registry records Microsoft SVG ZIP paths and hashes; no vendored icon bytes or private architecture |
| `documentation-mesh` | `C:\devdesk\Copilot\CopilotSessions\documentation-mesh-plugin\skills\documentation-mesh\SKILL.md` | Plugin metadata identifies Debashish Mishra as author |
| `folder-heatmap` | `skills\folder-heatmap\SKILL.md` in this repository | Repository-owned metadata-only scanner, offline report renderer and supporting documentation |
| `nse-advisor` | `C:\Users\mishrad\.copilot\skills\nse-advisor\SKILL.md` | Personal paper-trading research workflow |
| `speak` | `C:\devdesk\tools\copilot-speak\skills\speak\SKILL.md` | Context Mesh records direct creation from the user's Copilot Speak request; plugin metadata identifies `mishrad` |

### Additional Verona skill copy

`skills\verona` retains a complete prompt copy and setup README. Its documented
canonical source is
`C:\devdesk\homedesk\Verona\.github\skills\verona\SKILL.md`; Verona remains the
source of truth. This copy is outside `source-inventory.json` and the bulk
installer, and does not bundle the separate application, model assets or runtime.
See [the copy's setup guide](../skills/verona/README.md). Inclusion does not
activate narration or recording.

## Explicit omissions

The user explicitly requested that these skills be skipped:

- `daily-sev2-report`
- `outage-comms-formatted`

No documentation folder is created for either skill.

## Collections not imported

### BCDR-Skills

The BCDR repository is a shared extension collection. Git history shows most skills were authored by multiple team members. Only the two skills clearly initiated under Debashish Mishra's name were the two explicitly excluded skills, so the remaining team collection is not reclassified as personal work.

### AzRel-CopilotSkillsLibrary

The AzRel library is a curated multi-author repository with explicit per-skill owners. It is a reference collection, not a personal authored-skill set, and is therefore outside this archive.

### Bundled Azure and Agency skills

Skills installed under `.agents\skills` and `installed-plugins` are product/plugin payloads. Installation on the machine does not establish authorship.

### zmem

The local `zmem` link contains a host integration note that points to a skill shipped by the separate zmem project. It is a dependency used by the context skills, not treated here as an authored skill.

## Context Mesh follow-up inventory

The second provenance pass used `artifactProvenance.records` from Context Mesh and checked each candidate against current source files and repository history.

| Candidate | Decision | Evidence |
|---|---|---|
| `speak` | Included | High-confidence `created` record for `copilot-speak\skills\speak\SKILL.md`, direct user request, current source exists |
| `deep-explanation` | Excluded | The record was produced while inspecting skill infrastructure around the DRI workplan creation; the source no longer exists |
| `my-new-skill` | Excluded | Placeholder path used in sync-script usage guidance, not an implemented skill |
| `ev2-limits-validation` | Excluded | Git history attributes original creation to Suryansh Mishra |
| `asc-sds-phase2` | Excluded | Git history attributes the ASC migration skill collection to other engineers |
| `dri-workplan` | Removed by request | The user explicitly said this skill folder is not needed in this library |

## Snapshot policy

- For the original externally sourced skills, `SKILL.md` is copied byte-for-byte from the canonical source at inventory time.
- `source-inventory.json` stores the source path and SHA-256.
- Documentation may explain the source but must not silently repair or reinterpret it.
- A future refresh must report hash changes before replacing a snapshot.
- Source paths are historical provenance, not a guarantee that the original location will remain available.

### Current ClipFarm family refresh

The November26 request explicitly authorizes the complete 20-skill copy from
`Zanark/ClipFarm` at `80abfbbd20cf50b86f02cba4e8069dda73fbb19a`. This is a
private upstream; access is separate. All 20 normative snapshots retain exact
committed source bytes and their inventory hashes.

Nineteen definitions are new around the existing editorial core. They use the
substantive-runbook documentation profile and require an explicitly selected
current ClipFarm checkout, instead of silently publishing additional private
application code or claiming compatibility with the older bundled runtime.
At that refresh the inventory had 30 definitions and 11 default entries.
The [root README](../README.md) gives current counts; Verona remains a
separate copy.

The original earlier ClipFarm snapshot is retained in the core skill's history
folder. Its old explanatory edition is labelled historical; current operator
instructions are the new README/runbook and source snapshot. Introductory
private production-history sections/receipt paths may be omitted from public
explanatory runbooks; [the source manifest](clipfarm-source-manifest.json)
records original/published hashes and those transformations explicitly.
No context, private media, actual production ledger or new application engine
source is included in this refresh.

The December 12 cleanup addition is separate from the pinned 20-skill set.
Its `SKILL.md` and runbook match the reviewed ClipFarm working-tree copies.
The inventory records the normative SHA-256 and the base commit, not a
claim that the source file exists at that commit. The operator README is
adapted for library installation. No cleanup engine, private media or
context was copied.

## Repository-authored procedures

`open-market-tea` is a December10 repository-authored launch procedure,
commissioned for the separately prepared public Market Tea application.
Its normative skill and runbook are original here, reviewed against that
application's source57a54e3 and current CLI skill documentation. No application,
publisher RSS payload, local archive, credentials or preparation state is copied
into this library. Its runbook profile does not make cold-start recovery or
Copilot quota renewal a verified or authorized side effect.

`development-documentation-manual` is authored canonically in this checkout.
Its inventory source and destination identify the same repository-owned skill,
and its hash verifies those actual bytes. It is not described as an archived
external source. Its supporting source register separates discovered artifacts,
reviewed contracts, project-specific constraints and proposed reusable defaults.

The public synthesis does not reproduce private context bodies, operational
histories, personal evidence, recordings or third-party source code. Generalized
techniques are not a grant of source access or redistribution rights.
