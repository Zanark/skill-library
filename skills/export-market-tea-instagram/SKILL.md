---
name: export-market-tea-instagram
description: Render private Instagram review cards, captions and an offline gallery from prepared Spill the Market Tea stories. Use for Market Tea Instagram cards or an offline Feed ZIP handoff. Never uploads or posts.
---

# Export Market Tea Instagram drafts

1. Use the explicitly selected Market Tea checkout, `MARKET_TEA_ROOT`, or
   the review checkout selected by `open-market-tea`. Verify the existing
   loopback API has prepared stories. Do not start a writer or renew a budget
   just to export; report unavailable inputs.
2. From the selected checkout, use the existing Node and Playwright setup:
   `node --experimental-transform-types tools\export-story-cards.mjs --date YYYY-MM-DD`.
   The date is Asia/Kolkata publication date. Default to the small three-card
   preview; use `--all` only for an explicitly requested full date. Use
   `--story <exact URL>` for one item. `--include-receipt <path>` is for
   `--all` and a same-date receipt only; it can recover aged-out stories from
   the local archive, never substitute a different story.
3. Read the export receipt and report exported, skipped and not-ready counts
   separately. Inspect representative 3:4 PNGs and any exception; review the
   underlying story, badges, small note and caption. Share full absolute
   media paths and the gallery where generated. Keep drafts in the ignored
   output area. Do not put copied publisher photos or uncleared text into a
   publishable post; links and attribution are not permission.
4. Only when asked for a Feed ZIP, read version 2 of the producer template
   in the selected SocialMediaUploaderAutomation checkout. Use real data,
   `example: false`, the intended account, all required metadata, and one
   post and shared caption per ordered carousel. Keep incomplete or
   uncleared media in the private review output, not the ZIP, and report
   omissions. If required delivery metadata is missing, report the blocker.
   Use the uploader's offline `pack` and `preflight` to validate the root
   `index.html`, exact `media` paths and actual image bytes; review slide
   order. Keep the export receipt outside the package. Do not stage, upload
   or publish to Instagram.
