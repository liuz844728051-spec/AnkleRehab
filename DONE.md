# Task acceptance contract
> Complete these fields for each substantial task. Example gates are not verified results.

## Objective
- Intended outcome:
- Scope and exclusions:
- Deliverables:
- Target runtime and devices:
- Time/resource budget and stopping conditions:

## Acceptance gates
| ID | Observable acceptance criterion | Verification method | Evidence | Status |
|---|---|---|---|---|
| A1 | Core workflow meets requirements | Run end-to-end scenario | TBD | NOT RUN |
| A2 | Edge cases and errors are handled | Negative and boundary tests | TBD | NOT RUN |
| A3 | Outputs are usable | Open, build or run actual deliverables | TBD | NOT RUN |
| A4 | Security and privacy constraints hold | Inspect permissions, input handling, and data boundaries | TBD | NOT RUN |
| A5 | Layout is usable on intended devices (when relevant) | Inspect live desktop/mobile viewport | TBD | NOT RUN |

Adapt gates to the actual task. Never lower an acceptance gate to claim completion. Record PASS, FAIL, NOT RUN or BLOCKED with evidence.

## Handoff
- Passed:
- Failed:
- Not run:
- Blocked:
- Remaining decisions and risks:

## Acceptance record · functionality audit (2026-12-16)

- Base commit: `2b7ec1275a8f396ef3e591e0fece860e29aad6c3`
- Scope: 7 static HTML pages and their client-side behaviors. Preserve medical guidance, BMI threshold tables, embedded media, and existing feature intent.
- Deliverables: targeted fixes, reproducible offline regression tests and this record.

| Gate | Status | Evidence |
|---|---|---|
| Seven HTML pages: inline JavaScript syntax, static anchors, duplicate IDs, viewport meta, embedded media and downloads | PASS | `python tests/static-check.py .` — 7 pages, 26 embedded image payloads and 2 download payloads; no errors |
| Synthetic DOM/storage logic regression | PASS | `node tests/logic-mock.cjs .` — 16/16 passed; baseline 7 passed, 9 failed |
| Real Chromium desktop/mobile rendering and console | BLOCKED | Chromium launcher present but browser binary absent; browser test could not start |
| Physical camera, JPEG capture, actual optical flicker reduction, iOS store/share, actual print output | NOT RUN | Requires browser and/or compatible hardware |
| External reference links, live GitHub Pages publication, medical accuracy or clinical validation | NOT RUN | No external navigation or patient data used |

All PASS results above are explicitly limited to static or mocked logic assertions. No clinical content/threshold changes made. A live browser regression remains required before declaring end-to-end functionality or visual acceptance complete.
