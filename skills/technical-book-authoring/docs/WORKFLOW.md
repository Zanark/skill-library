# Authoring workflow

## 1. Establish the work and preserve the target

Read contributor rules, current documentation map, relevant TODOs, book contract,
source register, dirty work and edition instructions. Identify new authoring,
maintenance, conversion or presentation-only work. Do not treat generated files
as sources or another session's later edition as damage.

Use [the book contract](../templates/BOOK-CONTRACT.md) to record reader,
outcomes, cutoff, source/output roots, allowed changes, excluded inputs and
required formats. For full-book work the proposed default is editable manuscript,
PDF and offline HTML. Keep explicit smaller requests smaller.

Consult applicable current Context Mesh/reference threads read-only. Distinguish
the user's actual preference from one project's contract and an author's proposed
default. Never generalize historical numerical quotas or supplied-cover choices.

## 2. Research a bounded, declared corpus

Inventory relevant implementation, contracts, tests, guides, designs and actual
failure history. Inspect important source behavior, not only README descriptions.
Where available, use code intelligence for definitions/relationships and read
the resolved source; unresolved runtime dispatch remains unresolved.

For each claim, record evidence, version/revision, reviewed date, supported scope
and verification class. External product claims use authoritative primary sources
and explicit version limits. Separate current source, historical observations,
executed checks, illustrative models and proposals.

Define excluded scope and missing evidence explicitly. "Complete" must name a
subject boundary; it never means every unseen file, every line or all private
chats. Do not import a sibling manuscript or screenshots merely because they
exist. Publication requires independent permission.

## 3. Shape the book

Turn reader outcomes into a prerequisite-aware route. Prefer an opening problem
over an implementation inventory. Define meaningful Parts/chapter folders,
one-sentence chapter questions and cross-links. Keep newcomer and maintainer
routes over the same source.

Plan architecture and end-to-end flows before detailed components. Include real
algorithms/data structures and design-principle treatment. Put operation,
troubleshooting, verification and safe extension where the reader can use them.
Keep setup recipes/API lookup in linked task/reference guides instead of copying
them repeatedly into every chapter.

Create a coverage map: outcome -> chapter -> diagram/example -> practice/answer
-> evidence. This catches a polished chapter that never teaches its stated goal.
Deferred subjects retain a reason and impact, not an unexplained empty heading.

## 4. Author one representative vertical slice

Choose a chapter with a nontrivial mechanism and a useful failure case, not only
the cover/introduction. Follow [the chapter template](../templates/CHAPTER.md).
Explain the model from first principles, show a compact diagram and walk through
real or independently fictional inputs with intermediate state.

Ask a prediction question before revealing the next step. Explain a tempting
wrong approach. Change a meaningful condition for the retry. Add reasoning
questions and full feedback/rubrics with stable IDs and return links.
Review the prose for causal flow, source accuracy, assumptions and reader load.
Remove ceremonial jargon and repetition.

If full rendering is in scope, use [Production](PRODUCTION.md) to inspect actual
representative PDF pages now. Resolve tiny figures, unusable code widths,
orphan headings, answer leakage and poor chapter pacing before scaling.
Keep required human sample approval gates; otherwise continue autonomous agent
qualification without pretending the user accepted it.

## 5. Complete the manuscript and learning system

Apply the approved/qualified pattern to the remaining actual subjects, varying
structure where the content warrants it. Retain stable IDs. Cross-reference
shared fundamentals rather than duplicating explanations.

Check each chapter's outcomes against its prose, walkthrough, retry and answers.
Review code/arithmetical examples using an appropriate isolated check; record
unexecuted pseudocode instead of labelling it tested. Explain analogy limits,
complexity assumptions, state ownership and relevant failure windows.

Add glossary, references, beginner/maintainer routes, source cutoff and limitations.
Include a synthesis/capstone if it genuinely integrates the subject; it need not
be a large implementation project. Revisit earlier concepts in later questions
where useful, without copying the same exercise verbatim.

## 6. Produce and review an actual edition

Assemble only approved inputs. Preserve relative asset ownership, source code
formatting, front-matter handling and canonical technical bodies. Render a
separate candidate with the project's locked local tools and explicit prerequisites.
Missing tools are a visible blocker; never weaken security or silently substitute
an online service.

Perform manuscript/learning/source checks, browser layout checks, native-PDF
checks and actual visual review. Test offline reading independently. Use
[the review receipt](../templates/REVIEW.md), recording failures and actual
reviewed pages, not just a generic PASS.

Freeze source/asset/output identities, actual PDF page mapping and checksums.
Keep a historical companion bound to its old edition unless explicitly revised.
Do not renew a review from a previous hash after a rebuild.

## 7. Maintain and hand off

Update the documentation hub, affected README links without violating its role,
sources, workstream/evidence and owned continuity. Add material new, scoped
lessons to matching open reference threads; do not post a routine build log.

Hand off full absolute manuscript/PDF/reader/review paths and actual status.
List production blockers and important coverage/review gaps plainly.
Authorship, local qualification, human acceptance and remote publication are
independent. Commit/push/upload/deploy only within actual authority.

On later implementation changes, follow claim dependencies through figures,
examples, retries, questions, solutions and glossary. Update the living source,
then create a separately identified rendered edition if requested.
