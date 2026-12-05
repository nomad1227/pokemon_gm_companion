# AGENTS.md — mandatory project instructions

Planning handoff v0.1 · 2026-12-04. **Implementation is NOT authorized yet.** The owner has approved planning decisions and delivery of these specifications, not execution of milestone 1. Do not initialize a repository, install dependencies, create application files, run migrations, or modify live data until explicitly authorized. Read `docs/PROGRESS.md` first. These are planning documents, not evidence of working software.

## Read before working
Read PROJECT_OVERVIEW, REQUIREMENTS, DECISIONS, ROADMAP and PROGRESS in `docs/`, plus the relevant domain documents. Confirm the current approved milestone and task. Confirm the working tree, environment and database destination before any write. Treat approved requirements as binding; proposed technical details and OPEN items are not permission to invent requirements. Later explicit owner decisions supersede earlier proposals; record changes and update the affected specification. If documents disagree, stop the affected work, report the conflict and get owner approval. Do not interpret examples as production facts.

## Non-negotiable boundaries
- Never modify, rename, delete, change sharing on, run scripts against, or install triggers in original Google Sheets or their Apps Scripts. Extract read-only copies only. Never alter master SVG templates; populate a working copy.
- Never experiment on live campaign data or artwork. Development, tests and live use separate configuration, database and media roots. Fail closed on ambiguous environment. Use disposable/sanitized test data. No live migration, restoration, deployment or destructive action without specific owner approval and verified backup.
- Never commit credentials, private campaign data, original workbooks, personal artwork, backup archives, or live databases. Keep them outside the tracked repository; ignore generated and private files. Never push, merge a major milestone, or deploy without approval. Do not expose secrets in logs/reports.
- Enforce permissions server-side on every route, partial request, write, asset and future download; do not rely on hidden buttons. Do not weaken security or tests to pass a milestone. Do not use arbitrary executable GM formula input.
- No unapproved rules, new features, stack changes, major dependencies, recurring costs, external runtime services or public exposure. No VTT, dice engine, automated combat, weather, initiative, NPC Dex or Trophy Case. Record new ideas in BACKLOG; ask before expanding scope.
- No fake completion, silent data coercion, unverified claims or unexplained placeholders. Resolve regressions before new work. Preserve existing valid tests; a test change needs an explained requirement correction, not convenience.

### Python environment management

- Create and maintain a dedicated project-local `.venv` virtual environment.
- All project-specific Python dependencies must be installed within the virtual environment.
- All Python application commands, Django management commands and automated tests must use the virtual environment's Python interpreter.
- Never install project dependencies into the system Python environment.
- Never use `sudo pip` or `--break-system-packages`.
- Exclude `.venv/` from Git version control.
- Maintain reproducible dependency specifications.
- Configure VS Code to use the project's virtual environment interpreter.
- These requirements apply equally to Codex and any local AI development assistant.

## Authorized work cycle (after owner authorizes implementation)
1. Read context, inspect Git and verify development environment. Identify narrow next task within approved milestone and acceptance criteria. Surface blockers, proposed decisions and risks before affected work.
2. Implement only approved scope. Ordinary design details, code, tests, bug fixes, modest refactors and local checkpoints are autonomous within constraints. Request approval for significant dependencies, requirements or gameplay changes, visual redesign, architecture, costs, remote pushes and major merges.
3. Run targeted tests plus applicable full regression suite, lint/checks if established, and inspect actual browser behavior as appropriate. Report commands, outcomes, skipped tests and reasons. Never claim tests passed if not executed. Fix regressions.
4. Update domain docs, DECISIONS when owner approves changes, BACKLOG and PROGRESS. Record a local Git checkpoint after validated work; do not commit private data. Preserve unrelated changes; do not reset or force-push.
5. Report what changed, important files, tests/results, limitations, independent technical choices, commit/checkpoint, owner review instructions and next authorized task. Explain in plain language. Stop at every major milestone for owner acceptance. Merge/tag only after approval. Do not start next milestone without explicit authorization.

## Optional local AI development assistance (D-194)
Codex remains the primary developer. During M1, once implementation is authorized, optionally evaluate a local AI fallback for use when the owner's Codex Plus allowance is exhausted. Ollama with a compatible Codex CLI local provider, or Aider with Ollama, are candidates, not mandated dependencies. Start with a quantized 7–9B model appropriate to the laptop; benchmark speed, memory, practical context length, tool compatibility and editing reliability before use. No additional subscription or API charges are required for genuinely local inference; no paid service, hardware purchase or change to the approved application stack is authorized. Local AI is a development tool only, never a runtime dependency or a release requirement.

Both agents must follow these instructions, the same specifications, progress records, tests and Git policy. Use local AI only for narrow, clearly defined tasks (e.g., documentation, tests, CSS, small functions and simple bug investigation) in a separate development branch with restricted permissions and disposable/sanitized data. Do not run agents concurrently against the same working tree. Reserve complex architecture, database design, security, rules calculations, migration and difficult debugging for primary Codex. Record changes, actual test results, limitations and Git checkpoints in the shared project records before switching agents. Local AI may not approve milestones, merge major changes, deploy or access live campaign data or original sources. Require primary Codex review of significant local-agent changes and passing applicable regression tests before merging; existing owner approval gates remain unchanged. If local tooling is unsuitable, skip it without delaying development.

## Blocking gates
Detailed formula audit and approved edge cases before M4; field-level mapping/permission review before dependent models and endpoints; actual source exports before migration; TLS and backup/restore verification before real accounts/live data; mock gameplay and GM acceptance before playable release; final source reconciliation before cutover. See PROGRESS for unresolved items. Do not bypass a gate by assuming a default.
