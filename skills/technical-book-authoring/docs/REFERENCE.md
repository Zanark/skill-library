# Editorial, learning and evidence reference

## Authority vocabulary

| Class | Meaning |
|---|---|
| Explicit user preference | A directly stated choice, retained with its actual scope |
| Project-specific contract | Contributor/edition behavior that applies to that project |
| Observed pattern | Something actually inspected, not proof it is universally preferred |
| Proposed default | A reusable design choice to adapt to the target |
| Not verified | Missing/unexecuted evidence, never converted into a success claim |

The user explicitly selected BowserBOY as the main reference for this skill.
That is not final approval of this new package, every page of the reference,
or all of its implementation decisions.

## Book and chapter contract

A book has a reader, learning outcomes, prerequisite sequence, coherent chapter
questions, a source cutoff and stated coverage. Use numbered folders when
authoring a new project book; preserve established valid alternatives.
Parts group conceptual progress, not filesystem buckets.

For a substantive mechanism chapter, account for:

| Element | What the reader should gain |
|---|---|
| Motivation/outcome | A useful question they can answer afterward |
| Prerequisites/location | Why this concept appears now and where it belongs |
| Terms/model | Enough foundations to understand the explanation |
| Figure/walkthrough | State, ownership and important transitions |
| Invariants/alternatives | Why this design works and what it trades away |
| Worked example | Explicit assumptions, intermediate steps, result and check |
| Failure/counterexample | A plausible wrong approach and its consequence |
| Changed-condition retry | Transfer of the model to a genuinely different condition |
| Practice/feedback | Reasoning questions, explained answers or rubric |
| Connections/evidence | Next concepts, exact sources and remaining limits |

Not every chapter needs identically named headings. Introductory/reference
sections should not invent examples to fill a form. A collection of required
headings still needs semantic review for a genuine explanation.

## Algorithms, data structures and principles

For algorithms: problem, input/output, state representation, invariant,
transition/stopping rule, small trace, complexity under named assumptions,
boundary case, verification method and alternative.

For structures: identity/equality, access/update pattern, ordering, memory and
concurrency/ownership requirements. Do not replace a tiny bounded sort with a
heap just to create an algorithm chapter.

For principles: concrete source boundary, problem avoided, simpler/rejected
alternative, resulting benefit, cost and limitation. Ordinary functions do not
imply a class hierarchy or an implemented design-pattern framework.

## Assessment design

Use stable IDs such as `CH03-W01`, `CH03-R01`, `CH03-Q01`, `CH03-A01`,
`FIG-03-01`, plus stable chapter and outcome IDs. IDs are identities, not page
numbers. Renumbering the reading order must not silently break external links.

| Activity | Placement | Useful question |
|---|---|---|
| Prediction/pause | Just before a consequence is explained | What happens next, and why? |
| Worked example | After the necessary model | How do these inputs produce this result? |
| Retry | After the example and before its solution | Which assumption changes, and what must adapt? |
| Debugging exercise | Near a failure boundary | Which invariant failed? What observation discriminates causes? |
| Trade-off/application | End of a mechanism/chapter | Which option fits the changed workload, and at what cost? |
| Cumulative retrieval | A later relevant chapter | Can you reuse the earlier model without the worked trace? |

Answers explain the causal chain, assumptions, common misconception and how to
check the result. For open-ended work, supply a rubric and one defensible answer,
not a claim there is only one acceptable design. Multiple-choice distractors
should correspond to real misconceptions; letter recall and acronym trivia do
not demonstrate understanding.

Question -> answer and answer -> original question links must both work in
Markdown, delivered HTML and native PDF where those formats are delivered.
Put solutions after an attempt boundary or in a linked section; interactive
collapse is optional convenience and cannot be the print hiding strategy.
Do not silently remove answers from the print edition.

There is no universal quiz quota. Assess the chapter's material outcomes.
Generating ten questions does not prove ten distinct skills are taught.
Exposure, attempt, self-report, scaffolded success and independent explanation
are different observations. Record learner state only when requested, with
actual evidence and consent; never infer mastery from clicks or completed pages.

## Figures and prose

Prefer vertical flows for box/arrow mechanisms. Use sequence diagrams for time,
state diagrams for transitions and spatial drawings for geometry rather than
forcing every relationship into one chart type. Label coordinate spaces,
units, data/control paths, ownership and failure branches where they matter.

Every figure has a stable ID, caption explaining its teaching purpose, adjacent
verbal explanation and editable source. Image receipts identify source,
permission/provenance, capture/build identity and any transformation. Mark
mockups, synthetic fixtures, diagnostic lighting and stills of motion honestly.
Do not require a fresh illustration where existing approved art explains it.

Write in connected prose with concrete examples. Define acronyms once and put
reusable terms in the glossary. Explain where an analogy stops working.
Avoid "as we all know," repeated summaries, unsupported superlatives, corporate
status blocks and claims that a parser/compiler substitutes for explanation.

## Visual direction

The researched direction is a calm, readable technical book: serif prose,
contrasting code type, restrained accents, clear hierarchy, prominent chapter/
Part openings, running headers, printed folios, linked contents and bookmarks.
Use enough white space for reading, not forced sparse pages to satisfy a quota.
Keep long code/tables readable; split or edit with technical integrity instead
of shrinking everything.

For original covers, the title-panel/overlapping-illustration composition is a
supported direction. Follow current supplied-cover instructions first. Never
overlay duplicate lettering or regenerate/recolor an approved complete cover
merely to satisfy a template. Retain image resolution/searchability limits.
Publisher inspiration is not permission to copy brand, artwork or prose.

## Source and coverage record

A useful source row contains `id`, `claimIds`, role, owning path/public URL,
revision/date, reviewed span/symbol, supported scope and limitations.
Store private source receipts only in authorized private material. Public
references must themselves be safe to disclose.

A useful coverage row connects outcome, chapter, explanation/figure, example,
retry, exercise/answer and evidence, with included/deferred/unsupported status.
Hashes prove identity, not meaning. A valid span proves location, not that the
explanation is correct. "Not executed" and "historical result" remain visible.

## Edition identity

[The example edition record](../templates/edition.example.json) describes the
minimum useful relationships, not a universal executable schema. Replace its
nulls with actual measured identities; never use dummy zeros as real hashes.
Record source cutoff and source dirtiness separately from production revision,
output hash and review date.

Required concepts are canonical source, explicit ordered inclusion, assets and
rights, renderer/toolchain, artifacts, stable-ID-to-native-page mapping, review
scope and independent acceptance/publication states. Existing project schemas
can express them differently without being migrated.
