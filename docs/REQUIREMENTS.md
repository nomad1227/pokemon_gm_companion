# Requirements

Status: confirmed unless marked Proposed (P) or Open (O). MVP unless marked Post-MVP. Requirements are stable identifiers for tests and milestones, not implementation instructions.

| ID | Requirement |
|---|---|
| FR-01 | GM-created accounts with usernames/passwords, persistent personal-device login, logout, GM password reset and session revocation; no public registration or external auth. Multiple trainers per player; GM creates, assigns, edits and archives trainers. |
| FR-02 | GM-only Pokédex and ability reference management: import, search, create/edit custom species/forms/abilities. Retain species stats, typing, ability names/descriptions, movement, size, proficiencies, passives, saves and default artwork. No mandatory minimum level enforcement. |
| FR-03 | GM-only Move Dex: shared definitions, power choices, PP, descriptions, type, time, duration, range, dice and level scaling, structured modifier rules, custom content, bulk import validation/preview. Reference edits propagate to assigned moves/abilities, preserving individual overrides and current PP capped at max. |
| FR-04 | Player manages own trainer level (1–20), attributes, HP/max/temp HP, AC, speed, skills and saves, proficiency/expertise, profile, features, inventory, currency, notes, portrait, manual seen/caught counts and conditions; derived modifiers calculated. No enforced trainer creation/level-up mechanics. |
| FR-05 | GM creates unassigned or owned Pokémon, selects any species/level within approved level range, nickname, ability, moves and progression stats without learnset/minimum-level restrictions. Initialize from species; retain permanent identity. GM can transfer, archive, restore (P) and override derived values. Player can edit own Pokémon artwork, held items, inventory, notes, current HP/PP/conditions; GM-only stats read-only. |
| FR-06 | Each trainer has unlimited collection and ordered active party. Start 3 slots; +1 at 2,4,6 badges, max 6. Revocation decreases capacity; only owned nonarchived Pokémon, no duplicates. Detailed Current Party retains spreadsheet info and direct HP/PP/condition controls, shares underlying record with individual sheets. Collection card grid and trainer switcher. |
| FR-07 | Shared deterministic calculations: ability modifiers, PB, skills/saves, move power, AB/DC/damage scaling/STAB, description substitutions, override breakdown. Absolute/relative GM overrides persist until removed; structured rule editor (no arbitrary code). No dice rolls or combat adjudication. |
| FR-08 | Eight fixed gym badge definitions, GM award/revoke per trainer; unique award counts, display earned artwork and capacity. |
| FR-09 | Manual current HP/PP/conditions; basic user-triggered apply damage, use, restore and full restore. Preserve current value when maximum changes, capped at new max. No automatic healing/condition effects. Temporary HP handling O. |
| FR-10 | Free-entry trainer/Pokémon inventories: item name, quantity, optional notes; no Item Dex or mandatory categories. Separate held item field. Trainer currency and profile details. |
| FR-11 | Local artwork: custom trainer portraits, individual Pokémon overrides species default; missing asset fallback, ownership-protected retrieval. |
| FR-12 | Significant history for admin/progression changes (creation, transfer, evolution, levels, stats, moves/abilities, awards, overrides, archives, reference edits); actor/time/before-after proposed, GM read-only history proposed. Routine HP/PP/quantity adjustments need no comprehensive audit. |
| FR-13 | Read-only migration from local XLSX/supplementary files, authoritative GM reference data, player deck fields, preserve IDs where practical, reusable bulk species/move/ability import, preview/validation; no automatic external dataset replacement. Portable JSON export proposed; backup distinct. |
| FR-14 | Local application startup (terminal or shortcut), automatic polling, automatic gameplay saves, explicit permanent edit mode; manual Save/Cancel P; protected unsaved edits and visible save/error status. |
| FR-15 | Startup, graceful shutdown, daily running, pre-update and manual backups; deduplicate, configurable secondary folder, verified restore, protected live data. |
| FR-16 (Post-MVP) | GM authorizes evolution; player completes applicable changes. Species-dependent info updates, retain ID, nickname, ownership, notes, artwork, inventory and progression. Permission grant narrowly scoped; exact fields O. |
| FR-17 (Post-MVP) | Printable original SVG-based templates, PDFs from same effective stats, selective fields, per-user/per-template remembered preferences, optional continuation pages, individual trainer, individual Pokémon, trainer+party, trainer+collection. GM all, players own only. Preserve originals; Pokémon template pending. |

## Permission matrix (server enforced)
GM full authority over trainer/Pokémon records and reference/admin functions. Player permissions are restricted to trainers owned by authenticated account and Pokémon currently owned by those trainers. Selected trainer is navigation only; verify ownership on every request. Archived/unassigned data hidden from players by default (P).

| Object / field | GM | Player owner | Other player |
|---|---|---|---|
| Account, trainer creation/assignment, archive, session revocation | manage | no | no |
| Own account settings/logout | manage | own | no |
| Trainer profile, level, scores, HP/max/temp, AC, speed, proficiencies, features, inventory, currency, notes, portrait | edit | edit | no |
| Trainer name, hit die, inspiration, passive perception, background/hometown and template-only fields | edit | proposed edit/derived as appropriate; verify exact mapping | no |
| Trainer badges | award/revoke | read | no |
| Own party and collection | manage | select/reorder/read | no |
| Pokémon owner, nickname, species, level, sex/nature, max HP, AC, scores, movement, proficiency, feats, assigned ability/moves, move power, fourth slot, overrides | edit | read; exact sex/nature/feat policy O | no |
| Pokémon HP/temp HP, PP, conditions, artwork, held item, inventory, notes | edit | edit | no |
| Pokémon Poké Ball and membership information | edit | read; edit policy O | no |
| Complete species/move/ability references, internal metadata | manage | no | no |
| Assigned move/ability descriptions, effective stat and calculation breakdown | read | read only own | no |
| Evolution (post-MVP) | authorize/manage | only authorized fields | no |
| Imports, backups, history, configuration | manage | no | no |
| PDF exports (post-MVP) | all | own | no |

All permissions apply to URLs, query parameters, HTMX endpoints, submitted fields, bulk actions, media and PDFs. No unauthorized data in response payloads or hidden fields. Reject or safely ignore unauthorized changes consistently, with tests. Field matrix must be reviewed before dependent work; open fields default deny for edits pending approval.

## Nonfunctional requirements
- NFR-01: single campaign, one modular monolith on Linux laptop, works on LAN with internet disconnected; all runtime assets local. No required cloud, Node, Docker or AI runtime.
- NFR-02: responsive mobile/tablet player and laptop GM UI, accessible labels, keyboard/focus, contrast and touch controls, no reliance on color alone.
- NFR-03: server-authoritative, relational integrity, atomic updates and transfers, no lost unrelated edits, conflict protection, polling without clobbering drafts; preserve resource values on max edits.
- NFR-04: individual auth, role/object/field permissions, private assets, secure session handling, CSRF and input validation, restricted LAN and encrypted transport plan before live use.
- NFR-05: backups of database and media/config, restore tested; independent dev/test/live, no private data in Git, portable export; original sources never altered.
- NFR-06: maintainable by owner with very basic programming; Codex implements, tests, documents; mandatory acceptance gates, regressions fixed before proceeding.
- NFR-07 (P): 10 concurrent users, LAN ordinary pages <2 s, resource updates <500 ms, polling ~5 s, GM changes visible within 10 s in normal conditions; measure on actual devices, not guarantees.

## Explicitly excluded
Weather, initiative, Battle Control Deck, NPC Dex, Trophy Case, automated combat/rolls/effects/XP, enforced species min level/learnset, full player Dex access, other account visibility, live spreadsheet sync, multi-campaign, initial remote access. Print and formal evolution are deferred, not excluded. See ROADMAP and BACKLOG.
