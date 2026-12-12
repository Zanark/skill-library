# Instagram draft export runbook

The [Market Tea project](https://github.com/Zanark/SpillTheMarketTea) owns
`tools\export-story-cards.mjs`, the prepared .NET API, and the artwork.
The [local launcher](../open-market-tea/README.md) documents how to identify
the correct service. A healthy API with no eligible stories is not an export
success. Use the existing browser dependencies; no writer call is required.

A default preview limits the number of images before review. Use `--all` for
the dated gallery with captions; only a same-date prior receipt can request
archive recovery. The exporter writes into a new ignored timestamp directory.
Retain previous assets unless the user specifically asks for cleanup.

The separate uploader's version 2 template is required only for a requested Feed ZIP.
The local exporter receipt is not an uploader receipt. A generated card can
contain a publisher headline, so it remains private unless that text has
been cleared or replaced and the revised art reviewed. Packaging never
submits anything. Use the separate
[Instagram Feed uploader](../instagram-feed-uploader/README.md) for staging
or an explicitly requested publication.
