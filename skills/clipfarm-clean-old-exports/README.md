# Clean old ClipFarm exports

Preview verified exports older than seven days and their linked disposable
intermediates. The console lists the latest verified delivery, proposed
removals, reasons and logical bytes. Deletion requires explicit approval
and the matching preview plan ID. There is no schedule or HTML report.

Use the [external ClipFarm checkout install](../../docs/CLIPFARM-SKILLS.md)
with a checkout that already implements `clipfarm clean-old-exports`. The
library does not include that runtime. An older checkout skips this
definition without dropping its other compatible ClipFarm skills.

Read the [runbook](RUNBOOK.md) before applying, including what happens if a
retired clip has no backup. Source recordings, active projects, review
history, archives and unknown paths are not cleanup targets.
