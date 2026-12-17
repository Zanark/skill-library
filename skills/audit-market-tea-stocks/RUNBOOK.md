# Stock-badge audit runbook

Start with the exact source URL and browser edition. Read the story's evidence
before comparing implementation output. The shared `storyBadges` function in
[Market Tea](https://github.com/Zanark/SpillTheMarketTea) recognizes explicit
source mentions and separately consumes local editorial and market-analysis
receipts. Agreement with the helper checks rendering; it does not prove that
the helper found every instrument. Read headline and excerpt independently.

For example, four named jewellers in a reported group decline can each receive
the group badge, but not the same individual percentage. An IPO issuer can
receive an issuer label without receiving a trading ticker. An indirect link
needs evidence and a condition, not just a related industry.

## Trace the entity before judging the badge

1. Record the exact story URL, observed headline/excerpt revision and time.
   Identify the legal entity behind the brand, product or business unit.
   Follow each relevant ownership/control link to the first verified listed
   issuer, and check upstream when a second listed parent is relevant. Record
   relationship type and effective date. A proposed acquisition is not closed;
   a demerger or sale can invalidate an otherwise familiar alias.
2. Prefer dated exchange filings, prospectuses, annual reports and issuer
   disclosures for relationships; use an exchange or issuer share page for
   listing identity, share class and trading status. If sources conflict or a
   link is missing, say which step is unverified. An IPO offer is not a listing;
   a brand name or market label is not a ticker. Never guess a foreign ticker
   or substitute a domestically listed competitor for a foreign parent.
3. Ask what the event actually changes for the listed entity: transaction
   participation, ownership, revenue, costs, or contractual volume. Record
   confirmed exposure separately from a materiality claim or a price move.
   An order roundup can identify its platform owner without proving financial
   impact. A product teaser cannot establish a supplier contract. Keep former
   owners, competitors, and conditional suppliers separate from ownership.
4. Compare evidence with each edition's actual badge label, direction and
   explanation. Report missing verified identity, wrong or obsolete alias,
   unsupported direction, foreign coverage gap, publisher revision, and
   unavailable analysis as separate findings. Distinguish a full queue walk
   used to locate examples from a complete ownership review of every story.

Worked checks: Go Zero's operator and listed acquirer are distinct; check the
[acquisition filing](https://www.bseindia.com/xml-data/corpfiling/AttachLive/d7bca005-6d82-47b0-9ab8-be7cf899837f.pdf)
before mapping to `KWIL`, not a former parent's ticker. Carlsberg India's
[offer](https://www.carlsberggroup.com/newsroom/carlsberg-india-limited-announces-initial-public-offering/)
needs a separate IPO issuer label from its already
[listed parent](https://www.carlsberggroup.com/investor-relations/shares/).
Recheck offer and listing status on the audit date; these are dated examples,
not permanent recognition rules. Never turn either identity into an arrow
without event-specific evidence.

Use the [local launcher](../open-market-tea/README.md) to understand service
ownership, and the [sync skill](../sync-market-tea/README.md) for editorial
overlap only; neither replaces this read-only badge audit.
