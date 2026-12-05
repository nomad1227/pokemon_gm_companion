# Logical data model

This is a conceptual schema and field inventory, not Django models or a finalized physical schema. Use relational IDs, explicit relationships, validation and transactions; avoid duplicating spreadsheet columns. Field names below are semantic, not prescribed Python names. Preserve existing CharacterID/PokémonID where practical (P); otherwise map external IDs to stable unique internal IDs and preserve crosswalk. Names never primary keys. No multi-campaign model required.

## Entity and relationship inventory
| Entity | Cardinality / key fields | Integrity / authority |
|---|---|---|
| Account | ID, unique username, hashed password via Django, active status, GM/player role | One account owns zero or more trainers; GM manages accounts; session revoke |
| Trainer | ID/external CharacterID, account owner, name, level, portrait, archived status, six scores, max/current/temp HP, AC, movement, hit die, currency, inspiration, alignment, background, region, hometown, demographics, goals, personality, ideals, bonds, flaws, notes, seen/caught | GM creates, assigns; owner edits approved fields; level 1–20; each trainer independent |
| Species/form | Internal ID, optional National Dex number, name/form, type 1/2, size, base HP/AC, six base scores, movement, base proficiencies/saves, passives, ability links, default artwork; source/min level metadata | GM edits, custom definitions allowed; no min-level enforcement; number/name need not be unique across forms |
| Type | ID/name, visual token | Shared type reference, 18 standard types; custom types not confirmed |
| Ability | ID/name, description, source, archived | Shared definition; many species via SpeciesAbility; GM may assign independently of species list |
| SpeciesAbility | Species ID, ability ID, option/hidden indicator | Preserve reference slots; unique association/slot appropriate to source |
| Move | ID/name, type, power options, time, PP max, duration, range, shape, description, higher-level text, source/archived | Shared definition; no per-species eligibility enforcement |
| MoveCalculation | Move ID, dice tiers, modifier rule, dice purpose, attack mode, save type, flags, special handler, source/dice class | Structured enum and validated data; unsupported rule rejected/reported; exact schema O |
| Pokémon | ID/external PokémonID, nullable trainer owner, species ID, nickname, level, sex, nature, size, hit die, type(s) effective, max/current/temp HP, AC, six scores, movement, selected ability, fourth authorization, held item, Poké Ball, member since, notes/battle notes, portrait, archive status | GM creates/develops; player resources/custom fields only; unassigned GM-only; unique stable ID through transfer/evolution |
| AssignedMove | Pokémon ID, move ID, slot 1–4, selected power, current PP | Unique slot per Pokémon, slot 4 only authorized; max PP from reference/override; remove/reassign without carrying old move-specific override (P) |
| Proficiency | Trainer or Pokémon parent, skill/save identifier, state none/proficient/expert | One state per subject and skill/save (P); derived modifier; standard 18 skills and six saves |
| Feature | Trainer/Pokémon parent, name, text, ordering | Trainer/player managed, Pokémon GM feat policy O |
| InventoryItem | Trainer/Pokémon parent, free name, quantity, optional notes | No Item Dex; positive/nonnegative quantity and duplicate merge policy O |
| PartySlot | Trainer ID, Pokémon ID, slot index | Unique trainer/slot and Pokémon assignment; owner must match; max capacity from badge awards |
| Badge | ID, fixed eight definitions, name/order/artwork | Seed from authoritative GM database; not editable in normal UI; no custom badge creation |
| BadgeAward | Trainer, badge, awarded timestamp/status | Unique effective award; revoke changes capacity, history retained |
| Condition / assignment | Condition definition or simple label; trainer/Pokémon subject, condition | Manual only; exact list and custom conditions O |
| ArtworkAsset | ID/path, type, media metadata, owner/scope, provenance | Private local storage; authorization; no remote runtime dependency |
| StatisticOverride | Pokémon or assigned move subject, statistic key, absolute typed value OR relative numeric adjustment, optional reason, actor/time | GM-only; persist until explicitly removed, one mode per key P; dependent calculation ordering O |
| ChangeHistory | Event ID, subject stable ID, actor, timestamp, action, before/after | Significant admin/progression events; append-only application interface P; not a combat log or undo |
| ExportPreference (post-MVP) | Account, template type, selected fields/preset | Per-user/per-template remembered |
| EvolutionAuthorization (post-MVP) | Pokémon, target species, authorized actor/player, status, timestamps, allowed fields | Narrow one-time grant P; review scope and expiry before building |
| ApplicationSettings | Single campaign config, backup path/preferences, etc. | GM; secrets separate |

Some entities may be grouped or fields rather than tables. Avoid generic polymorphic ownership without integrity; choose explicit foreign keys or simple common abstractions. Collection is query of owned nonarchived Pokémon, not copied records. Assigned move references definition; remaining PP individual. Skills: Acrobatics, Animal Handling, Arcana, Athletics, Deception, History, Insight, Intimidation, Investigation, Medicine, Nature, Perception, Performance, Persuasion, Religion, Sleight of Hand, Stealth, Survival. Verify actual spreadsheet skill mapping before coding. Six saves STR/DEX/CON/INT/WIS/CHA.

## Stored vs derived
Store level, scores, max/current resources, proficiency states, assigned references, power choice, inventory, badge awards, overrides. Calculate ability modifiers, PB, skills/saves, AB/DC/damage, effective move type/descriptions, party capacity and HP percentage centrally. Do not persist redundant calculated cells as truth. Import legacy outputs only as reconciliation evidence. Species starting scores/HP/AC/movement copied into individual at creation; future progression independent. Shared move/ability definition changes live; keep current PP capped, preserve overrides. Species typing/default art reference behavior proposed; whether later reference species edits update existing individuals is O (distinct from confirmed evolution). Do not silently reset individual stats. Custom art > default species art > missing placeholder.

## Lifecycle and transaction boundaries
GM creates unassigned or directly assigned Pokémon; nullable owner, hidden from players if none. Transfer atomically clears former party selection, changes owner, retains ID, all stats, resources, moves, inventory, notes/artwork/overrides, records history; previous access revoked; new owner collection, not auto-party (P). Release/archive preserves record, removes from active gameplay; retirement archives trainer with associated access/party effects to specify. Restore P; permanent destructive deletion is not ordinary workflow and needs explicit approval. Prevent destructive deletion of referenced definitions; archive for future selection while preserving existing references (P). Disable account without deleting records. Evolution modifies same Pokémon; species-dependent info updates, progression not reset; retain nickname, ownership, inventory, notes and custom artwork. Formal GM authorization/player completion post-MVP. Exact field update list to approve.

Badge revocation: capacity decreases, no Pokémon deletion; recommended same transaction with GM/player selection of party members removed from active party, or block until valid. Fourth authorization revocation: remove/deactivate fourth assignment with explicit confirmation; preserve history and never remove Pokémon. Exact UI/reconciliation pending. Enforce invariants in DB where expressible (unique constraints, range checks, FKs), and transactional domain operations for cross-record rules. Avoid relying solely on form validation.

## Open before dependent implementation
Physical Django field types/lengths, nullability, indexes, deletion FK policies, archival restoration scope, species form identifiers and duplicate reference names, movement representation, item quantity, conditions, resource bounds/temp HP, stat override dependency ordering, archived trainer Pokémon visibility, reference edits invalidating assigned powers, exact evolution fields, full field-level permission matrix. Confirm with owner where rules/behavior affected; ordinary implementation details may be chosen and documented by Codex. M2 physical schema and migrations are documented below; other entities remain conceptual.

## Implemented M2 physical schema

`accounts.User` extends Django `AbstractUser`: a stable integer primary key, unique username, Django password hash, active/staff/superuser flags and standard Django profile, permission and login fields, plus `role` (`gm` or `player`) and nonnegative `session_version`. Django groups and permission tables are present but do not grant campaign GM access: the application checks the role and active state. Account management creates player accounts only. The first synthetic development GM is created by the interactive `bootstrap_gm` command. The application exposes no GM promotion, demotion or GM disable operation.

`trainers.Trainer` has a stable integer primary key, name (up to 150 characters), required owner foreign key to the user and an archived Boolean. The foreign key protects the account from deletion while trainers refer to it; no permanent deletion workflow exists. Multiple trainers may refer to one owner. GM-only forms create, reassign, rename and archive active trainers. Archived trainers remain accessible to the GM but are excluded from player queries. No Pokémon or gameplay fields are implemented.

Django's database-backed session table stores session data; a version recorded at login is compared to the account's current session version on every authenticated request. Revocation, disablement and re-enablement advance that version. The external-ID mapping remains deferred until source uniqueness and mappings are verified.
