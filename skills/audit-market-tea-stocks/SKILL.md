---
name: audit-market-tea-stocks
description: Audit Market Tea stock, index and IPO badges and trace brands to verified listed entities across localhost, GitHub Pages and optionally a specified Instagram gallery. Read-only.
---

# Audit Market Tea stocks

1. Use the explicitly selected Market Tea checkout, `MARKET_TEA_ROOT`, or
   the review checkout selected by `open-market-tea`. Reuse a healthy
   loopback reader and API for a local audit; an unavailable edition is a
   blocker for that part, not permission to start preparation or reset calls.
2. Inspect the requested stories in a disposable browser against
   `http://127.0.0.1:3101/` and
   `https://zanark.github.io/SpillTheMarketTea/` as applicable. Never mark
   stories read or save them. For an all-story audit, walk the visible default
   Brief once, record the starting queue count and unique story IDs, and
   explicitly report a partial scan if the queue changes or cannot be read.
   Join editions by exact original URL and mark title/excerpt revisions.
3. Check what is actually rendered against the headline, bounded RSS excerpt,
   available local API evidence and `frontend\market-tea-web\lib\story-badges.ts`.
   Count omitted named instruments separately from unsupported links and
   conditional indirect hypotheses. Distinguish cash equities, indices and
   IPO issuer labels; never invent symbols or infer a per-stock move from a
   group figure. Grey means unclear or unassessed, not unaffected.
   For named brands, products and subsidiaries, follow the current ownership
   or operating chain and verify each material link with dated filings,
   prospectuses or issuer disclosures. Verify the legal issuer, exchange,
   symbol and listing status separately. Distinguish a current parent from
   a former parent, franchisor, competitor or possible supplier.
   See `RUNBOOK.md` for evidence and reporting rules. Report a verified foreign
   listing even when out of product scope; never present it as an NSE ticker.
   A verified relationship is not proof of material impact or price direction.
4. If asked to include an Instagram gallery, inspect only the exact existing
   `index.html` and its sibling `receipt.json`. Compare their badges with the
   matching story and the actual PNG when present. A missing PNG means the
   pixels were not audited. Never regenerate, delete or post media as an audit.
5. Report observation time, per-edition coverage, exact discrepant URLs,
   expected versus observed badges and evidence. Separate findings from
   unavailable feeds or analysis. Pages has no local stock-analysis service:
   shared recognition does not guarantee identical inputs or all indirect
   exposure. Do not edit the app or publish findings externally.
