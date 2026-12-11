# Market Tea comparison runbook

Use the [local launcher](../open-market-tea/README.md) when asked to open the
prepared reader. For comparison only, reuse the healthy localhost API without
launching the reader or starting preparation. Check that the selected application
checkout includes the [comparison tool at its original source revision](https://github.com/Zanark/SpillTheMarketTea/blob/cb5e385bc1ad34cb148c71f5274420e4f4b483e9/tools/compare-public-tea.mjs).
A checkout without that tool cannot run this preflight. Do not switch, reset,
or replace an active application checkout to make the tool available.

Run `node tools\compare-public-tea.mjs` in that checkout with its existing
Playwright dependencies and Microsoft Edge on Windows. The checker walks the
actual deployed Brief's default All feeds queue in a disposable browser and
reads the local API once. A title and bounded excerpt must match in addition
to the exact URL; changed source text is not eligible even if a local draft
exists. Readiness means both local Tea and ELI5 are available, not that the
draft is cleared for release. An unreadable public deck means unknown overlap.

The report contains URLs and counts, not source text or drafts. Installing or
running the skill does not alter Pages. Any eventual editorial overlay needs
separate publication review and must preserve plain RSS for nonmatches.
