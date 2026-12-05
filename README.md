# Pokémon GM Companion — planning handoff

Version 0.1 · December 4, 2026

A private, locally hosted browser companion for a physical Pokémon tabletop RPG campaign. This archive contains **14 Markdown planning documents only**. It is not an application, installer, repository scaffold or completed technical audit. The owner has approved the workflow and package; development has not been authorized.

## Start here
Read `AGENTS.md`, then `docs/PROJECT_OVERVIEW.md`, `docs/PROGRESS.md` and `docs/ROADMAP.md`. The owner should review the package and unresolved items before authorizing implementation. Codex must observe the authorization boundary in AGENTS.md.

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
Installation, startup/shutdown, network access, routine maintenance, backup and restore instructions will be written and tested during implementation. No commands are provided yet by design. Source assets and campaign records are intentionally not bundled; keep original files and credentials in a protected location separate from Git. Source references are recorded in MIGRATION_PLAN.
