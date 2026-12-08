# Security and privacy

## Restricted means stop, not use another route

Never bypass a denied content read, tool restriction, ownership boundary or
prohibition on publishing confidential material. Do not copy it with another
tool, reconstruct it from history, encode it, or put it in an encrypted public
blob to evade that restriction. Metadata awareness is not authority to inspect
or transmit the body. Record the unresolved recovery requirement privately.

Public repositories are readable by arbitrary people, tools and future agents.
A skill is public instructions, not access control. Hidden filenames, character
encoding, split key fragments, algorithms that derive a key from repository
bytes and password hints all fail when an observer has the same inputs.

## Safe redaction preserves originals and meaning

Default to a separate candidate export. Never replace the only private STATE,
MEMORY or JOURNAL with `[redacted]` and call that preservation. Do not log removed
values in diffs, maps, public receipts or issues. Credentials are excluded and
reprovisioned, not redacted into a recoverable public secret backup.

Review entities, relationships and substance, not just obvious tokens. Private
incidents, people, unreleased architecture, commercial details and local paths
may remain confidential even after names are changed. Some documents cannot
be made public safely; author an original process-only summary or omit them.
Check filenames, Git history, images, EXIF, PDF layers, notebook output, ZIP
members and binary metadata where relevant. A scanner cannot semantically
clear everything. Do not read excluded material to make a scan appear complete.

## Encryption is for authorized backup, not publication permission

When a separate permitted backup is appropriate, prefer an existing approved
maintained encryption workflow. The age project documents public recipients
(`age1...`) and private identity files; this package contains neither keys nor
an age dependency. Recipient/public-key material can be public. The private
identity or passphrase cannot be in the same repository, its history, releases,
LFS, CI logs, issue bodies, skill source, derived filenames or deterministic
recipe. A wrapped private identity is useful only if its independent wrapping
secret remains independently protected.

Use an authorized secret manager or separately secured offline recovery
location outside the deletion scope. Keep a second approved recovery route
when policy requires it. Record only non-sensitive instructions for requesting
access; no secret values, capabilities or password clues in the public handoff.
Do not put passphrases in shell arguments, environment dumps or transcripts.
Verify approved key access and decrypt a downloaded backup in isolation before
claiming the original can be removed. Encryption whose key will be deleted is
data loss, not preservation.

Even public ciphertext requires explicit rights/policy clearance and destination
authorization; filenames, sizes and timing may leak information. The safe
default here is approved private storage, not a public encrypted upload.
No new key generation, dependency installation or upload occurs merely because
this skill is loaded. A lost key/corrupt backup is a visible blocker.

## Git history and previous exposure

Changing today's file or adding an ignore rule does not remove older commits,
forks, clones, cached views or previously published release assets. If an actual
credential was exposed, revoke/rotate it first through its authorized owner.
Do not repeat it in reports. Coordinate any separately approved history cleanup;
never silently force-push, disable branch protection or destroy collaborators'
work. Do not republish a dirty all-refs bundle to avoid reviewing history.

## Restore and cleanup are privileged boundaries

Treat archives and restored scripts as untrusted until reviewed. Reject path
traversal, external links, existing-target overwrites and unexpected members;
hashes alone do not authenticate an untrusted source. Do not auto-run hooks,
installers, inbox requests or operational commands. Re-authenticate with normal
current grants instead of restoring old host permissions or agent capabilities.

Check active writers, shared worktrees, links and installed support before any
separately approved targeted cleanup. Never generate an executable broad delete
script from a heuristic inventory. Whole-checkout removal stays an operator
decision outside this package's execution.
