# Progress and recovery log
> Use for substantial or long-running tasks. Record milestones and evidence at meaningful checkpoints; this file is not an independent scheduler. Do not include secrets or personal data.

## Current status
- Task:
- Last updated (with timezone):
- Current milestone:
- Completed:
- Next action:
- Budget / stopping condition:
- Blockers:

## Log
| Time | Workstream | Change or finding | Command/evidence | Result | Next action |
|---|---|---|---|---|---|

When resuming, inspect the current repository and DONE.md before repeating verified work.

## Audit log · 2026-12-16

| Milestone | Finding and change | Result |
|---|---|---|
| Ankle rehab (both copies) | Valid JSON of the wrong shape (e.g. null) prevented checklist startup; validate array before restoring completion | Mock regression passes |
| BMI | Previous result remained visible after inputs changed, even when invalid; invalidate on form input/change, recalculate on explicit submission | Mock regression passes |
| Coalition | Storage denial/corrupt JSON prevented dates and checklist operations; add in-memory fallback, validate stored shape, preserve manually selected phase when changing patient alias or side; add local-storage/privacy reminder | Mock regression passes |
| Camera | Failed camera restart retained old stream and enabled capture; clean stopped stream/UI, serialize startup, disable conflicting controls during scan; avoid false success on unusable samples or failed final FPS reapplication | Mock regression passes |
| Hallux/profile | Tested timer/state transition and mobile navigation handler with synthetic DOM; no code changes | Mock regression passes |
| Independent static checks | Checked all 7 HTML pages, 26 embedded image payloads, 2 embedded download payloads | Passed |
| Browser gate | Browser binary unavailable | Blocked; do not claim visual or hardware validation |

Re-run offline from repository root: `node tests/logic-mock.cjs .` and `python tests/static-check.py .`. The latter also uses Pillow to decode image payloads when installed.
