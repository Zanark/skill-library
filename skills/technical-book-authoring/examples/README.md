# Spotlight: a small original teaching example

This is an independently fictional planetarium control, written to demonstrate
the book-authoring contract. It is not an implemented product or evidence of
real hardware behavior. The mechanism and numbers are teaching assumptions.

Read [Chapter 1 - When two people hold the same light](chapters/01-shared-light/README.md).
It includes foundations, a captioned editable vertical SVG, traced state,
a broken alternative, a changed-condition retry and linked explained answers.
The Python block is an isolated executable model, not production hardware code.

The fixture is a **Markdown chapter**, not a rendered PDF/offline-HTML book.
No native-PDF, human acceptance, accessibility or deployment qualification is
claimed. Full-book tasks using the skill must still complete their actual
production/review contract. The edition JSON under templates is also only
a template, not a build command.

## Source and coverage

All prose, the model and SVG in this example are original package-authored
teaching material; no private project bodies or external artwork are included.
The source of the model is the explicit assumptions in the chapter itself.
The broader authoring research is [recorded separately](../docs/RESEARCH.md).

| Outcome | Explanation / figure | Worked / retry | Practice and feedback |
|---|---|---|---|
| Explain why a single boolean loses ownership | State model, Figure SP-01 | SP-W01 | SP-Q01 / SP-A01 |
| Predict behavior with simultaneous controls | Set invariant and trace | SP-W01 / SP-R01 | SP-R01 / SP-AR01 |
| Diagnose stale events across lifetimes | Failure window and limits | Changed restart scenario | SP-Q02 / SP-A02 |

Beginner route: the complete chapter in order.
Maintainer route: invariant -> model/trace -> failure window -> answer rubric.
This specimen needs no dedicated second algorithm chapter; a full application
book should make that decision from its actual subject rather than copy a quota.
