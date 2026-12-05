# Project progress and handoff status

Date: 2026-12-04 · **17/17 foundational planning stages discussed and approved at the decision level. The owner formally approved M1 and M2 after manual review.** M2 closure is authorized; M3 requires separate authorization. The planning package is not a fully audited migration plan.

## Completed planning
Discovery, initial workbook/script analysis, high-level requirements, gameplay rules, scope/MVP, UX, stack, logical data model, modular architecture, rules design, printing, migration, authentication/security/backups, testing, 12-milestone roadmap, Codex workflow. All 14 planning documents created. GM workbook metadata, representative row formulas and all 830 named rows of move metadata A:K rechecked read-only during handoff; findings in RULES_ENGINE. Original sources not modified. M1 provides a development foundation and tests.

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

Gates block dependent implementation or deployment, not all of M1. Some are ordinary technical choices, others require GM decision. The formula audit is partial. M1 added a development-only foundation and tests. M2 adds a minimal trainer model and database migrations; no Pokémon models, campaign import, PDF generation, real data or deployment exists. No source assets are bundled. Source links in MIGRATION_PLAN are provided by owner and may require access.

## Optional development tooling (D-194)
The owner reports the following completed benchmark; these are owner-reported results, not measurements independently repeated by Codex:

| Model | Speed | Total response time | Result and limitations |
|---|---:|---:|---|
| Qwen3.5:4b | 4.47 tokens/s | Approximately 4 min 56 sec | Correct core calculation and comprehensive valid-input coverage; exception tests were inconsistent and Boolean validation insufficient. |
| Qwen2.5-coder:7b | 3.34 tokens/s | Approximately 3 min 27 sec | Correct core calculation; input validation was inadequate and exception tests unreliable. |

Hosted Codex remains the primary agent. Local models may assist with narrow tasks under AGENTS.md; autonomous local agent integration is deferred. Qwen3.5:4b is the preferred candidate for further evaluation. Do not install additional models or development tools. The benchmark does not establish broader reliability, context capacity or integration compatibility. Local AI remains optional, not an application dependency or milestone gate.

## M1 foundation and validation
The dedicated `milestone-1-initialization` branch contains a local-only Django foundation, pinned dependencies, project-local virtual environment configuration, basic template/CSS, fixed development data paths and an in-memory test database. No live settings are provided. The server rejects non-local bind addresses. Development paths reject symlinks and the database rejects multiple hard links. The initial page is a foundation status page, not a campaign feature. Git ignores the local environment, databases, common private source/asset formats and generated files.

On Python 3.12.3, `.venv/bin/python manage.py check` passed, `.venv/bin/python manage.py test --verbosity 1` passed all 9 tests, and `.venv/bin/python -m pip check` found no broken requirements. The local server returned HTTP 200 for the page and stylesheet and was stopped after the check. The owner subsequently inspected the application, verified the automated tests and formally approved M1. Django 5.2.20, asgiref 3.13.0 and sqlparse 0.6.1 are installed in `.venv`. No real campaign data, migration, account or production configuration was used.

The closure review removed private source links and example campaign identifiers from current tracked documents. Those references remain in pre-existing Git history; history has not been rewritten. Recover source locations from the owner's private records when needed.

Closure verification reran `.venv/bin/python manage.py check` and the full `.venv/bin/python manage.py test --verbosity 2` suite: system checks passed and all 9 tests passed. `.venv/bin/python -m pip check` reported no broken requirements; installed packages match the three pinned versions. Tracked paths and common credential patterns were reviewed, and the virtual environment, development database, private directory, backup archive and environment file were confirmed ignored. This review is not a guarantee against every possible secret.

## Current authorized task
M1 closure is complete. The owner approved M2 after successful manual acceptance testing and authorized its closure, including merge, tag and push. Stop after closure; do not begin M3 without separate authorization.

## M2 implementation and acceptance — 2026-12-04
Owner approved the seven M2 planning decisions and authorized implementation on `milestone-2-database-authentication`. Before changes the working tree was clean, the fixed local development SQLite file was zero bytes with no tables or migration history, and no existing database needed deletion or replacement. Initial account and trainer migrations have been applied to this development database. The implementation full run passed 26 tests, including the original 9; the owner subsequently completed successful manual acceptance testing and formally approved M2. No live data or original sources were accessed.

### M2 validation and owner review

- `.venv/bin/python manage.py migrate --noinput`: applied Django auth/contenttypes/sessions and initial accounts/trainers migrations to the pre-existing empty isolated development database. `showmigrations accounts trainers sessions` showed the initial migrations applied.
- `.venv/bin/python manage.py check`: passed; `.venv/bin/python manage.py makemigrations --check --dry-run`: no changes; `.venv/bin/python -m pip check`: no broken requirements.
- `.venv/bin/python manage.py test --verbosity 1`: 26 tests passed in the isolated in-memory test database, including the nine M1 tests.
- Local server startup attempted on `127.0.0.1:8000` but the sandbox denied binding (`Operation not permitted`); no visual browser review was possible. Django's test client exercises the implemented forms and request flows, including CSRF. The owner subsequently completed manual acceptance testing and reported that all implemented functionality works as expected.
- No live data or original sources accessed; no new dependency or production configuration introduced. At implementation handoff the development database contained schema only; the owner was given instructions to create synthetic accounts for review.
- Outstanding: final session expiry, trusted TLS, firewall and backups before real accounts; legacy identifiers/source mappings before migration; archived trainer restoration and Pokémon effects before dependent work. No M3 work is authorized.

### M2 closure verification — 2026-12-04

The owner reports successful manual acceptance testing of all implemented functionality and formally approved Milestone 2, including its closure, merge, annotated tag and push. Closure regression `.venv/bin/python manage.py test --verbosity 2` passed all 26 tests, including the nine M1 tests, in an in-memory test database. `.venv/bin/python manage.py check` passed; `.venv/bin/python manage.py makemigrations --check --dry-run` reported no changes; `.venv/bin/python -m pip check` found no broken requirements. Tracked paths and common credential patterns were reviewed; local databases, virtual environment and generated/private paths are ignored. This review cannot guarantee the absence of every secret or private item. Historical private source references noted in the M1 closure record remain in earlier Git history; history was not rewritten. No M3 implementation, live data access, live migration or deployment is authorized.
