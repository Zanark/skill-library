# Instagram Feed Uploader

Validate a delivery, rehearse a post without sharing it, or publish a mixed
batch of photos, carousels and vertical Reels to a specified account.
See [the skill](SKILL.md) and [operating runbook](RUNBOOK.md).

The default library install includes the skill instructions only. Use a
separately available, version-2-compatible SocialMediaUploaderAutomation
checkout, Node.js 20.10 or later, and the dependencies in its `Instagram`
directory. Set `SOCIAL_MEDIA_UPLOADER_ROOT` to that checkout if invoking
the skill from elsewhere. The standalone uploader runs without Copilot.
Browser operations require manual sign-in to the intended account.

This is a portable companion authored for the library from the uploader's
version 2 repo-local workflow, not a copy of the application or its data.
