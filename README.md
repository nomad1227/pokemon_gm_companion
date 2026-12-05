# Pokémon GM Companion — planning handoff

Version 0.1 · December 4, 2026

A private, locally hosted browser companion for a physical Pokémon tabletop RPG campaign. The owner has approved Milestone 1, and this repository contains an initial local development foundation as well as the planning documents. Milestone 2 is not yet authorized. It is not yet a playable application or a completed technical audit.

## Start here
Read `docs/PROGRESS.md`, `AGENTS.md`, `docs/PROJECT_OVERVIEW.md` and `docs/ROADMAP.md`. Codex must observe the authorization and safety boundaries in AGENTS.md.

| Document | Role |
|---|---|
| AGENTS.md | Mandatory agent boundaries and work cycle |
| docs/PROJECT_OVERVIEW.md | Purpose, scope and approved stack |
| docs/REQUIREMENTS.md | Functional and nonfunctional requirements, permission matrix |
| docs/ARCHITECTURE.md | Application, deployment, concurrency and security design |
| docs/DATA_MODEL.md | Logical entities, fields, lifecycle and integrity |
| docs/RULES_ENGINE.md | Confirmed rules, observed formula behavior and audit gates |
| docs/DESIGN_SYSTEM.md | Role-specific visual and interaction direction |
| docs/MIGRATION_PLAN.md | Read-only extraction, mappings, validation and cutover |
| docs/TESTING_STRATEGY.md | Tests, acceptance criteria and quality gates |
| docs/ROADMAP.md | Twelve approved milestones and dependencies |
| docs/DECISIONS.md | Consolidated decision history and status |
| docs/PROGRESS.md | Planning status, blockers and next authorized work |
| docs/BACKLOG.md | Deferred features and open issues |
| README.md | Package guide; eventual operating guide |

## Future operating documentation
For the local development foundation on this machine, from the project directory run:

```bash
.venv/bin/python manage.py runserver
```

Visit http://127.0.0.1:8000/ on the same laptop. Stop the server with Ctrl+C in the terminal. This is a development-only page: do not use real accounts or campaign data. To run the automated checks:

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py test
```

The virtual environment uses the pinned packages in `requirements.txt`. Full operating, LAN, backup and restore instructions will be written and tested in later milestones. Source assets and campaign records are intentionally not bundled; keep original files, private source locations and credentials in a protected location separate from Git. Source descriptions are recorded in MIGRATION_PLAN.
