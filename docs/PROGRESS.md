# Project progress and handoff status

Date: 2026-12-04 · Planning package v0.1. **17/17 foundational planning stages discussed and approved at the decision level. 0/12 development milestones started. Implementation authorization: NOT GRANTED.** Owner approved the final workflow, documentation structure, Git policy and ZIP delivery. This package is a consolidated draft specification, not completed engineering or a fully audited migration plan.

## Completed planning
Discovery, initial workbook/script analysis, high-level requirements, gameplay rules, scope/MVP, UX, stack, logical data model, modular architecture, rules design, printing, migration, authentication/security/backups, testing, 12-milestone roadmap, Codex workflow. All 14 documents created. GM workbook metadata, representative row formulas and all 830 named rows of move metadata A:K rechecked read-only during handoff; findings in RULES_ENGINE. Original sources not modified. No test application exists.

## Open gates and ownership
| Gate | Open work | Required before |
|---|---|---|
| G-01 | Review this package and explicitly authorize implementation; no code/scaffold/install yet. | M1 |
| G-02 | Pin compatible Python/dependencies; available disk, Linux runtime config; finalize actual module layout and physical schema, dependent field permissions. | M1/M2 and dependent work |
| G-03 | Obtain local XLSX and all three populated decks, source snapshots, complete field mappings, fixed badge seed, IDs, source conflicts and image extraction. Other two player decks not inspected. | M3/reference and M10/full import |
| G-04 | Exhaustive formula-by-formula audit; trainer/party formulas, all distinct variants, source fixtures and 2024 reconciliation. Confirm explicit MOVE + STAB branch and unresolved/Varies behavior; no invented rule defaults. | M4 |
| G-05 | Resolve temp HP/damage handling, resource bounds, starting PP, override cascades, invalid power changes, badge/slot revocation selection, archive/restore behavior, exact sex/nature/feat/Poké Ball/member-since permissions, conditions, passive perception and template-only fields. | Before affected features |
| G-06 | Exact visual tokens, typography, layout, Save/Cancel and real device review. | M5–8 |
| G-07 | LAN TLS/cert trust, session expiry, network/firewall/server settings, backup consistency/retention/secondary folder and restore tests, concurrency measurements. | Before real accounts/live deployment, M9 |
| G-08 | Full test import, asset extraction, source authority reconciliation, mock play, performance/security acceptance. | M10 |
| G-09 | Evolution allowed fields/authorization scope, future Pokémon template, SVG population and renderer fidelity, print overflow/inventory mapping. | M11; Pokémon template not MVP blocker |
| G-10 | Fresh final snapshots, all approved retained features, migration report, backup, owner cutover. | M12 |

No blockers to review of planning package. Gates are blockers to dependent implementation or deployment, not all to M1. Some are ordinary technical choices, others require GM decision. Document and resolve deliberately. The formula audit is partial, not complete. No PDF generation, schema, application code, tests, installation commands, Git repository, migration or deployment created. No source assets bundled. Source links in MIGRATION_PLAN are provided by owner and may require access.

## Optional development tooling (D-194)
Owner approved optional local AI assistance as a secondary development tool when Codex Plus usage is exhausted. Evaluate during M1 after authorization; hardware performance, model choice and tool compatibility are unverified. Follow the restricted workflow in AGENTS.md. This adds no mandatory gate, cost, application dependency or scope change. No local AI software has been installed or configured.

## Next authorized task
Owner reviews documents and explicitly authorizes implementation when ready. Until then only planning clarification and specification revisions are allowed. Once authorized, start M1 only; read AGENTS and ROADMAP; report plan, changes, test results, limitations and checkpoint; stop at approval gate. Never treat delivery of this archive as permission to code.
