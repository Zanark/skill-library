# Repository retirement

Preserve a project so it can be resumed after its local checkout and original
chat are gone. This is a recovery-first audit and execution procedure, not a
shortcut around privacy restrictions or an automatic cleanup command.

| Read | Purpose |
|---|---|
| [Skill entry](SKILL.md) | Execution contract and hard stop conditions |
| [Architecture](docs/ARCHITECTURE.md) | Private ledger, export and independent restore boundaries |
| [Workflow](docs/WORKFLOW.md) | Inventory through remote verification and cleanup proposal |
| [Reference](docs/REFERENCE.md) | Dispositions, coverage and completion semantics |
| [Security](docs/SECURITY.md) | Redaction, history, key custody and restricted sources |
| [Examples](docs/EXAMPLES.md) | Fictional public-context, private-original and cache cases |
| [Operations and testing](docs/OPERATIONS-AND-TESTING.md) | Commands, helper limits and verification |
| [Research](docs/RESEARCH.md) | Reviewed primary guidance and transfer limits |
| [Resume template](templates/RESUME.md) | Public-safe entry point for a future session |
| [Private ledger template](templates/preservation-ledger.example.json) | Per-path decisions and required-original recovery |
| [Restore drill](templates/RESTORE-DRILL.md) | Record actual cold-restore evidence |
| [Retirement report](templates/RETIREMENT-REPORT.md) | What is recoverable, blocked or intentionally lost |

## Start without changing the project

Python 3.10+ and an existing private output directory are enough for the
metadata-only helper. This fictional command does not approve any files:

```powershell
python "C:\devdesk\homedesk\skill-library\skills\repository-retirement\scripts\inventory.py" --root "D:\Projects\Lantern" --output "E:\PrivateRecovery\lantern-inventory.json"
```

The output must be new and outside the scanned root. It contains private
filenames and paths; do not commit it. The scanner includes hidden/ignored
entries, but reads no file contents, makes no Git/network requests and never
classifies anything as publishable or safe to delete.

## What completion means

There are two deliverables: reviewed recoverable material at approved remote
destinations, and proof that a new isolated checkout can use it without the
original machine's hidden inputs. Public-safe continuity is an authored,
possibly lossy derivative, not a backup of private originals.

A secret hidden beside encrypted data in a public repository is not protected.
Only public encryption recipients may be stored publicly; private identities
or passphrases belong in a separately recoverable approved secret store.
This package implements **no encryption, upload or deletion runtime**.

## Installation

The library installer copies `SKILL.md` and rebases its support root to this
checkout. Supporting docs/templates/script remain checkout-backed. A personal
installation is not a backup of those files: if retiring this library itself,
verify a remote clone restores them and deliberately rebind the installation.
Do not claim already-open Agency sessions automatically reloaded the new skill.

Unlike `folder-heatmap`, this skill owns the preservation/recovery decision
process, not a visual disk-size map. `context-offload` still owns live context;
`context-mesh` discovers related state but does not publish private stores.
The development/documentation manual supplies tracking and artifact conventions.
