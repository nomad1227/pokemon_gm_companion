# Approved development roadmap

12 milestones approved; no dates, quality over speed. Each milestone broken into small testable tasks by Codex when authorized. No placeholders instead of accepted functionality, no advancing without GM approval and passing tests. New scope in backlog. Security/testing incorporated from start, not postponed. All milestones NOT STARTED. Implementation requires separate owner authorization.

| Milestone | Deliverables and dependencies | Acceptance gate |
|---|---|---|
| M1 Project initialization | Repo/project organization, reproducible Python/Django environment, dependency versions, dev/test/live separation guards, initial tests and common template/CSS foundation. | Starts in dev, tests run, cannot accidentally target live. |
| M2 DB and authentication | Core models/relationships, migrations, accounts, multi-trainer ownership, sessions, role/field protections. Finalize dependent logical fields before implementation. | Persistent records and denied unauthorized requests. |
| M3 Reference databases/import | Pokédex/forms/abilities, Move Dex/metadata, fixed badges, custom refs, local artwork, bulk preview/validate/import. Need actual source copies/mapping. | Import approved source refs with no source modifications; custom refs work. |
| M4 Rules engine | Complete audit gate first; ability/PB/skills/saves, AB/DC/damage/STAB/scaling, special cases, structured custom editor, absolute/relative overrides and breakdown. | Approved golden fixture and regression tests pass. |
| M5 GM administration | Dark theme dashboard and player/trainer admin, create/assign/unassigned Pokémon, transfer/archive, manual progression, moves/abilities/fourth authorization as needed, badge awards, overrides, history. | GM can perform retained administrative tasks securely. |
| M6 Trainer sheets | Player theme, mobile/tablet tabs and character switcher, profile, stats/skills/features, HP/conditions, inventory/currency/counters, portraits. | Players manage own trainers; no cross-account access. |
| M7 Pokémon sheets | Stats default, moves/abilities, resource controls, feats, held items/inventory/notes, art fallback, calculations and read-only GM fields. | Own Pokémon reference and permitted edits; GM-only fields protected. |
| M8 Party/collection | Detailed Current Party parity, card grid, active order, badge unlock/revocation, fourth move, shared direct controls. | Complete simulated encounter using detailed party within limits. |
| M9 Operational readiness | LAN Gunicorn, local assets/internet independence, polling/concurrency, session/security/TLS, automatic/manual backup, secondary path/restore, startup/shutdown and operating docs. | Actual laptop and simultaneous clients verified; isolated restore succeeds; security review before real accounts. |
| M10 Migration rehearsal/mock gameplay | Full test import, mapping/reconciliation report, browser/device/performance/security tests, mock session and fix regressions. | GM accepts playable MVP using representative test data. |
| M11 Post-MVP functionality | GM-authorized player evolution workflow, print trainer and Pokémon SVG integration when template available, selective fields, combined PDFs/preferences/continuation. | Deferred requirements and regression tests pass; no original template edits. |
| M12 Final migration/deployment | Fresh local exports, validated final import/art, initial production backup, security/regression, operating/recovery docs, GM acceptance. | Explicit GM cutover to authoritative app; original Sheets unchanged. |

M1–4 foundation; M5–8 playable feature build; M9–10 readiness/MVP; M11–12 full replacement. Dependencies largely sequential; small overlaps within approved milestone allowed if needed. M11 Pokémon print may wait for template; any split/cutover scope change needs GM approval. No real campaign records used before approval, backup and security gate.

## Optional M1 development tooling (D-194)
Evaluate a local AI fallback (Ollama with compatible Codex CLI local provider or Aider) when M1 is authorized. Benchmark a small quantized model on the existing laptop, check local-only operation and task/tool reliability, and establish a restricted branch-based handoff following AGENTS.md. This is optional, not an M1 acceptance gate or an application dependency; all 12 milestones, scope and acceptance gates remain unchanged.

## Standard milestone cycle
Read specs/current state → plan bounded task → implement → targeted and regression tests → resolve failures → document decisions/progress → local Git checkpoint → GM review → approved merge/tag → next milestone authorization. Agent may decide ordinary implementation details, not gameplay/scope/stack/cost/security changes. Report tests actually run, defects, independent decisions and next step. See AGENTS.
