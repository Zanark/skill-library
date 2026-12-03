# Running an ELI5 holding review

## What belongs where

The canonical skill/template live in
`Zanark/StonksSniper`, `.github\skills\stonks-sniper-report`.
This library mirrors those files byte-for-byte; update canonical source first.
The source application is not bundled here. Neither are actual portfolios,
screenshots, datasets or reports. Put those in a private session artifact folder.

## Start

1. Read [SKILL.md](SKILL.md), then the verified application's
   `.github\skills\stonks-sniper-lab\SKILL.md`.
2. Read [report-template.html](report-template.html). Resolve every placeholder
   from supplied holdings, executed receipts or explicitly labelled unknowns.
3. Use the application's existing Python environment and documented lab commands.
   Record exact data dates, costs, input hashes and all compared results.
4. Explain the preferred conditional action for money already invested.
   Separate keep, sell some, sell all and add NEW money. Unknown horizon,
   additional-loss budget or live data limits the affected recommendation.
5. Write one private offline HTML report. Keep a version of any report replaced.
   Retain complete original detail and relative local screenshot links.

Example request:

> Review the holding I supply using actual Stonks Sniper history. Explain it
> like I am five, using familiar picture stories and no market jargon at all.
> Add this as ELI5 without replacing the existing Simple explanation or full
> Technical report. Use exactly those three headers, in that order.
> Give small next steps, not a promised recovery date.

## Optional personal installation

The application repository already discovers its `.github\skills` entry.
For use elsewhere, copy SKILL.md and report-template.html together into a
**new** `stonks-sniper-report` folder under the agent's supported personal
skills location. Do not overwrite an existing different skill without review.
This only installs instructions; it does not install or launch StonksSniper.

The library bulk installer installs SKILL.md alone. Its instructions explain
where to find the companion template in this retained checkout or the
application checkout. It never silently installs the application's dependencies.

## Visual and evidence checks

- Exact headers are ELI5, Simple, Technical, in that order. All three are
  independently collapsible. ELI5 starts open; Technical starts closed.
- Preserve the existing Simple body, diagrams, definitions and initial state;
  adding a child explanation does not replace or rewrite it.
- Critical data-date/freshness warnings are outside all three sections.
- The front story has no market jargon, even with definitions, and no glossary.
  Read its prose, captions and picture descriptions without the detailed report.
- Explain technical terms at first use in Simple and Technical; retain Simple's
  word helper and Technical's complete glossary. Neither belongs in ELI5.
- At least eight distinct diagrams explain real concepts rather than repeat
  arrows. Label toy stories as made-up, not real prices. Real charts belong in
  detail and need dates, units and scales.
- Include losing and no-entry cases, biggest falls, costs and unsold units.
- Existing units are not cash, and a cash-start no-trade result did not sell them.
- Verify actual keyboard/mouse toggling, narrow screens and local screenshots
  in an available browser. Static parsing alone is not visual qualification.
- Remove all template tokens. No remote scripts/fonts/CDNs/trackers.
- Keep personal data out of Git, shared memory and social boards.

## Publication checks

Compare mirrored skill/template hashes with canonical source and update the
new source-inventory entry. Run `scripts\Validate-SkillLibrary.ps1`.
Use the existing public-payload catalogue process against only the intended
publication state; do not capture another author's dirty work.
Record unrelated baseline failures without fixing or publishing them.

No human comprehension, investment suitability, predictive accuracy or future
profit is established merely by a report rendering correctly.
