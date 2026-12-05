# Testing and acceptance strategy

Confirmed: every major milestone all applicable tests pass; no weakening/removing valid tests to mask errors; GM manual approval; mock play before live; regressions resolved before new work. Django test framework and Python Playwright approved. Tests isolated from live DB/media; disposable fixtures; no source writes. Test results must be actual, not assumed.

## Test layers
Unit tests for deterministic calculations/validation (no browser); integration for transactions, persistence and permissions; browser E2E for GM/player flows and touch/responsive behavior; migration fixtures/dry runs, backup/restore and security tests. Keep representative fixtures synthetic or sanitized. Document test commands/results in PROGRESS. Test both positive and negative behavior, failure modes, boundaries and recovery. No arbitrary coverage quota; exercise each approved rule and permission.

## Required test matrix (initial)
| ID / area | Test and expected behavior |
|---|---|
| T-R01 | Ability scores 1/6/9/10/11/12/20 → −5/−2/−1/0/0/+1/+5. Odd negatives floor. |
| T-R02 | PB at levels 1,4,5,8,9,12,13,16,17,20 → 2,2,3,3,4,4,5,5,6,6; invalid levels rejected. |
| T-R03 | Skill/save none/proficient/expert: score 14, L5 → +2/+5/+8; verify all stat mappings and mutually exclusive states after approval. |
| T-R04 | Move modes Auto/blank/melee/ranged, selected stat valid/invalid/single/multiple/Varies; damage tiers at 4/5/9/10/16/17, ordinary STAB matches either type only for damage, explicit MOVE + STAB branch, healing/reduction/fixed/LEVEL, Struggle/Revelation Dance, description substitutions. Source fixtures and exact expected results require audit. |
| T-R05 | L1 Electric DEX12 Tackle +3 1d6+1, Thunder Shock +3 1d6+3; L5 Thunder Shock +4 1d12+4. GM-approved reference fixture verification required. |
| T-R06 | Badge counts 0–8 → 3,3,4,4,5,5,6,6,6; duplicate badge doesn't count; revocation at threshold reconciles active party without deletion. |
| T-R07 | Fourth move blocked until authorized; revocable; preserve unrelated moves and history. Test removal workflow once specified. |
| T-R08 | HP 12/20 → new max25 =12/25; 18/20→max15=15/15; PP 3/5→max10=3/10; 8/10→max5=5/5. Damage/use/restore/full restore; zero/max boundary and temp HP after decision. |
| T-R09 | Base +5 relative +2→+7, after base +6→+8; absolute +7 unchanged; remove→base. Persist on progression/evolution/reference change; move replacement exception and cascade tests once approved. |
| T-A01 | GM create/disable account, reset password, revoke sessions; individual login/logout and persistent session; disabled/revoked cannot access. |
| T-A02 | Owner can view/edit own trainer and allowed Pokémon fields; other account denied via URL, HTMX, forged POST, search, bulk, media, later PDF. Verify response contains no leaked fields. |
| T-A03 | Player cannot create/assign trainer/Pokémon, change nickname/level/moves/ability/overrides/badges, access full Dex/import/backups/admin. GM allowed. Field-specific negative tests incl mass assignment. |
| T-A04 | Unassigned/archived Pokémon not visible to players, transfer revokes prior owner access atomically; two trainers same account separate party/badge/inventory. |
| T-A05 | CSRF, session invalidation, private media, path traversal, upload validation, production host/TLS/firewall config; verify no public exposure. |
| T-D01 | Persistent IDs through rename/species change, no duplicate slot, no dangling foreign keys, prevent deletion of referenced definitions. |
| T-D02 | GM transfer retains stats/HP/PP/art/inventory/overrides, clears old party and access; archive/restore behavior validated; unassigned creation works. |
| T-D03 | Reference move/ability edits propagate, independent remaining PP and overrides persist, max decrease clamps; invalid power changes reported. |
| T-C01 | Concurrent GM level edit and player HP delta both persist; concurrent deltas applied once; stale edits detected, poll doesn't overwrite drafts; transfer race denies stale owner. |
| T-C02 | Simulated network loss during save shows failure/unsaved; recover without duplicate delta or silent overwrite; polling background/foreground behavior. |
| T-U01 | Player login→trainer default, switch trainer→correct party/collection/badges, Stats default Pokémon tab, card grid, full detail Current Party with shared controls. |
| T-U02 | Permanent edit mode, autosave resources, touch controls, keyboard/focus, readable stats, responsive layouts; actual phone/tablet and laptop. |
| T-U03 | GM creates and assigns Pokémon, sets level/moves/ability, overrides, awards/revokes badges, transfers/archive; all views reflect changes. |
| T-M01 | Read-only local exports, no source writes, IDs/field counts verified, conflicts/missing art reported, dry-run no writes, repeat import safe, no silent data loss. |
| T-B01 | Backup triggers, consistent DB+media snapshot, checksums, version, retention, secondary folder failure; restore isolated and compare records/assets. Abrupt stop recovery. |
| T-B02 | Environment guard rejects live target from dev/tests, secret/private data excluded from Git, restart persistence. |
| T-P01 (post) | Both roles only authorized exports, all four combinations, preferences persist, correct effective stats, original SVG hash unchanged, US Letter dimensions/typography, artwork/overflow continuation and blank fields. |
| T-E01 (post) | GM authorizes evolution, correct player only, exact permitted adjustments, preserve ID/owner/notes/art/inventory/overrides, one-time completion and revocation behavior. |

## Proposed performance and device targets
At least 10 concurrent users test load, typical LAN page <2 s, HP/PP save <500 ms, polling ~5 s, GM changes visible within 10 s under normal conditions. Not measured guarantees. Test real laptop with representative data and simultaneous clients; include SQLite contention, images and failure conditions. Chromium, Firefox, Safari/WebKit where practical; actual Android/iOS if used. Internet disconnected but LAN connected; all assets/auth/features must work. Record test conditions and exceptions for owner review.

## Milestone acceptance and release
Every milestone has acceptance gate in ROADMAP. Run new and existing regression tests, resolve failures, review documentation and Git checkpoint. GM approves before merge/next milestone. MVP mock session with disposable/imported test data: all current players connect, manage own trainers and Pokémon, view detailed party, use resources, GM administers progression and permissions, changes persist, offline internet works, restore backup successfully. No live campaign data until explicit approval and verified security/backup. Full replacement additionally requires post-MVP evolution/print, reconciled final migration and owner cutover; unfinished Pokémon print template blocks that feature only, not MVP. M1 and M2 automated test results are recorded in PROGRESS; later milestone tests remain unimplemented.
