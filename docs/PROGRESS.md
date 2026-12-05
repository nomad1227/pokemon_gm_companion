# Project progress and handoff status

Date: 2026-12-04 · **17/17 foundational planning stages discussed and approved at the decision level. The owner authorized M1 only.** The repository existed before implementation and M1 is underway on a dedicated branch. The planning package is not a fully audited migration plan.

## Completed planning
Discovery, initial workbook/script analysis, high-level requirements, gameplay rules, scope/MVP, UX, stack, logical data model, modular architecture, rules design, printing, migration, authentication/security/backups, testing, 12-milestone roadmap, Codex workflow. All 14 documents created. GM workbook metadata, representative row formulas and all 830 named rows of move metadata A:K rechecked read-only during handoff; findings in RULES_ENGINE. Original sources not modified. No test application exists.

## Open gates and ownership
| Gate | Open work | Required before |
|---|---|---|
| G-01 | Owner reviewed the onboarding and authorized M1; later milestones require separate approval. | M1 authorization satisfied |
| G-02 | Pin compatible Python/dependencies; available disk, Linux runtime config; finalize actual module layout and physical schema, dependent field permissions. | M1/M2 and dependent work |
| G-03 | Obtain local XLSX and all three populated decks, source snapshots, complete field mappings, fixed badge seed, IDs, source conflicts and image extraction. Other two player decks not inspected. | M3/reference and M10/full import |
| G-04 | Exhaustive formula-by-formula audit; trainer/party formulas, all distinct variants, source fixtures and 2024 reconciliation. Confirm explicit MOVE + STAB branch and unresolved/Varies behavior; no invented rule defaults. | M4 |
| G-05 | Resolve temp HP/damage handling, resource bounds, starting PP, override cascades, invalid power changes, badge/slot revocation selection, archive/restore behavior, exact sex/nature/feat/Poké Ball/member-since permissions, conditions, passive perception and template-only fields. | Before affected features |
| G-06 | Exact visual tokens, typography, layout, Save/Cancel and real device review. | M5–8 |
| G-07 | LAN TLS/cert trust, session expiry, network/firewall/server settings, backup consistency/retention/secondary folder and restore tests, concurrency measurements. | Before real accounts/live deployment, M9 |
| G-08 | Full test import, asset extraction, source authority reconciliation, mock play, performance/security acceptance. | M10 |
| G-09 | Evolution allowed fields/authorization scope, future Pokémon template, SVG population and renderer fidelity, print overflow/inventory mapping. | M11; Pokémon template not MVP blocker |
| G-10 | Fresh final snapshots, all approved retained features, migration report, backup, owner cutover. | M12 |

Gates block dependent implementation or deployment, not all of M1. Some are ordinary technical choices, others require GM decision. The formula audit is partial. M1 adds a development-only foundation and tests; no campaign models, PDF generation, migration, real data or deployment exists. No source assets are bundled. Source links in MIGRATION_PLAN are provided by owner and may require access.

## Optional development tooling (D-194)
Owner approved optional local AI assistance as a secondary development tool when Codex Plus usage is exhausted. The owner deferred evaluation until after the core foundation and instructed that no additional models be downloaded now. Hardware performance, model choice and tool compatibility remain unverified. This adds no mandatory gate, cost, application dependency or scope change.

## M1 foundation and validation
The dedicated `milestone-1-initialization` branch contains a local-only Django foundation, pinned dependencies, project-local virtual environment configuration, basic template/CSS, fixed development data paths and an in-memory test database. No live settings are provided. The server rejects non-local bind addresses. Development paths reject symlinks and the database rejects multiple hard links. The initial page is a foundation status page, not a campaign feature. Git ignores the local environment, databases, common private source/asset formats and generated files.

On Python 3.12.3, `.venv/bin/python manage.py check` passed, `.venv/bin/python manage.py test --verbosity 1` passed all 9 tests, and `.venv/bin/python -m pip check` found no broken requirements. The local server returned HTTP 200 for the page and stylesheet; a graphical browser/device review was not performed. The server was stopped after the check. Django 5.2.20, asgiref 3.13.0 and sqlparse 0.6.1 are installed in `.venv`. No real campaign data, migration, account or production configuration was used. Local AI evaluation remains deferred by the owner. Review and approval at the M1 checkpoint remain outstanding.

## Next authorized task
Owner review of the M1 checkpoint. Do not merge, push or begin M2 without approval.
