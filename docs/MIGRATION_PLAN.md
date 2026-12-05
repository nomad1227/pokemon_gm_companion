# Migration plan — read-only sources

Confirmed: original Google Sheets, Apps Scripts and master templates are not altered in any way. No sharing changes, renaming, triggers, synchronization, or writeback. Local XLSX exports and supplementary assets only. Existing GM reference data authoritative; no automatic replacement or expansion by external datasets. Reusable GM bulk species/move/ability imports with preview/validation. Keep all source copies private outside Git.

## Source register
| Source | Locator / status | Use |
|---|---|---|
| GM Database | https://docs.google.com/spreadsheets/d/1esO_WvhyC92B2JAYN0n9RjZVkjjU110hZ_vczKsCbOU/edit | authoritative reference, assigned Pokémon, IDs, badges |
| Master Player Deck | https://docs.google.com/spreadsheets/d/11o2dPjQ8bhUGHodgJhvl3cwU6R2PoQQhQhmtEHl9x4/edit | structural/formula reference, not live data |
| Populated deck (Dusty) | https://docs.google.com/spreadsheets/d/1YYC7OwrsXUoLA3O-_bMp7AjWfPQzgddJ_S3UWIK-vCo/edit | representative player data; previously inspected |
| Other two populated decks | export required; not directly inspected | trainer/player-maintained Pokémon data |
| Apps Scripts | code.gs, artwork.gs, securePlayerDecks.gs (supplied as text) | legacy behavior reference, not executable migration dependencies |
| Printable trainer templates | trainer-sheet-1-weathered.svg, trainer-sheet-2-weathered.svg | original print-only assets; not bundled |
| Pokémon printable template | in development | deferred |
| Obsidian vault | separate | no import requirement |

Source links are private references; do not publish. GM metadata rechecked 2026-12-04. Tabs: Cover, Pokedex, Move Dex, Player Pokémon, Weather, NPC Dex, Roll Initiative, Battle Control Deck, Badges, Players, _Combat Data, _Player Status, _Badge Awards, _NPC Options, _Move Stat Options. Weather/Battle Control Deck/NPC Dex/Roll Initiative/_NPC Options excluded; assess useful hidden calculation metadata regardless of obsolete names. Master tabs Cover, Character Sheet, Current Party, Pokémon Sheet, Trophy Case; populated example includes Manny individual tab. Trophy Case excluded. Previous analysis found three registered players. Do not assume this count is current at migration.

## Field mapping (initial, not exhaustive)
| Destination | Source and authority |
|---|---|
| Species/form | Pokedex A:Y: No., name, types C:D, ability names/text E:J, AC K, max HP L, speed M, prof N, six scores O:T, size U, proficiencies V, passives W, saves X, image Y. |
| Ability | Pokedex E:J, deduplicate carefully by verified name+description; conflict if same name differs. |
| Move | Move Dex A:K: name,type,power1,power2,time,PP,duration,range,dice metadata,description,higher levels; inspect remaining columns. |
| Move calculation | _Combat Data A:Q and X:Y (name, dice L1/L5/L10/L17, modifier,purpose,mode,save,powers,shape, six flags, class/source); V:W species min level; R:T row-dependent helper formulas not reference records. |
| Trainer identity/owner | Players registry and CharacterID, associate account manually; deck Character Sheet authoritative player fields. |
| Pokémon identity/GM fields | Player Pokémon A:Z (trainer,name,species,types,level,sex,nature,max/current HP,AC,ability/text,speed, six scores/mods), AA:BR four 11-column move groups; BS feats, BT notes, BU held items, BV PokémonID, BW nickname formula, BX CharacterID, BY image. Preserve GM-assigned values; distinguish computed outputs vs independent input. |
| Assigned move | Player Pokémon slots names AA/AL/AW/BH, power AB/AM/AX/BI, reference PP AG/AR/BC/BN and other calculated fields. _Move Stat Options effective AC:AF. Current PP if actually available from player data; missing PP report and GM-approved initial values. |
| Player resources | Individual Pokémon sheets / Character Sheet authoritative current HP/temp, items, battle/general notes, inventory, profile, currency, skill selections. _Player Status cache secondary/reconciliation only; not full backup. |
| Party | Player Character Sheet J30:J35 observed selections; Current Party derived views. Resolve nicknames to permanent IDs; ambiguous names flagged. |
| Badges | Badges and _Badge Awards, reconcile checkboxes/IDs, fixed eight definitions; awards GM authority. |
| Artwork | Player custom Pokémon cell images/URLs where available, GM artwork fallback; trainer portraits, species artwork, badge images locally stored. |

Exact cell mappings for every deck, individual field, embedded image, and formula must be recorded and verified before migration implementation. Distinguish missing from blank/zero. Source conflicts reported; do not silently overwrite newer player data with cache. Preserve existing CharacterID/PokémonID where practical; external crosswalk otherwise. Source join by IDs; name only as validated legacy fallback.

## Legacy script behavior to preserve conceptually
Earlier static analysis: GM-only automation; secure v2.0 is primary provided script. It writes authorized roster and per-Pokémon data, creates/renames tabs by PokémonID, initializes HP only if blank, preserves player fields, collects HP/temp/slot/held item/battle notes into status. Regeneration only restores GM-assigned information. Artwork add-on supports custom and fallback. Legacy scheduled/manual/edit sync mechanisms are not to be reproduced. Actual installed triggers not verified; don't execute scripts. Some legacy caches and status may be incomplete after sync failures; verify against source deck. No claim all deck data has been recovered.

## Procedure and acceptance
1. Acquire fresh local XLSX snapshots and all three populated player decks, script copies, supplementary images/values as required; record date, provenance, checksums and source counts. User manually stops using Sheets during final extraction; do not change sharing/permissions or source files. Keep untouched local originals and separate working copies. Export formulas and displayed/cached values; Google-specific functions may not evaluate offline, so capture authoritative displayed results separately as necessary.
2. Profile headers, hidden tabs, unique IDs, blanks/errors, duplicates, formulas and asset references. Complete formula audit in RULES_ENGINE before M4. Confirm mapping with GM and review missing fields. Record field-level authority, source row/cell/ID and transformation. Never silently invent data.
3. Dry run reference imports, accounts/trainers, Pokémon assignments, player-managed fields, badges, party, resources, local artwork. Validate all references, IDs, capacity, permission, resource bounds and calculation outputs. Reusable bulk import supports preview, diff, conflict report and explicit commit; repeat imports should not duplicate records (P); use transactions and reject partial corruption. Custom refs remain intact unless explicitly approved for update.
4. Download/retrieve approved artwork during migration, verify actual images and permissions, local paths and integrity, preserve original bytes if practical; detect missing/inaccessible images, duplicates, unsafe file types. XLSX may not preserve Google in-cell images/links, so manual/supplementary extraction may be needed. No external URL dependency during play.
5. Report counts per entity/source, inserted/updated/skipped/conflict, unresolved IDs, missing images, malformed formulas, invalid capacities, rule differences and source checksums. GM reviews; compare representative records and all key counts. Validate read-only source handling; no unapproved normalization.
6. Rehearse full import into isolated database, mock play with disposable/sanitized data, reconcile any gameplay updates before final migration. Sheets remain authoritative until explicit cutover; no permanent dual sync. After MVP and deferred scope approved, capture final source snapshot, backup target, import and verify, owner accepts new system. Originals stay unchanged; operationally stop updating them, not technically lock them. Rollback plan: keep original source and validated backup, pause new writes, reconcile changes with GM before returning to prior system; no automatic writeback.

Portable structured JSON export/import and CSV support proposed in addition to XLSX and full operational backup; specify versioned format and scope before build. Full backup includes DB/media/config and is not merely an export.
