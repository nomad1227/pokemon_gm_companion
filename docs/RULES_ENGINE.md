# Rules engine specification — draft with source audit

Baseline Pokémon 5e (2024), explicit homebrew and owner-approved spreadsheet behavior take precedence. Statistical reference only. GM manually handles Pokémon level-ups/HP/AC/score increases per P5e, players manually maintain trainer stats. No automated progression eligibility, dice, combat, condition effects, XP or recovery adjudication. GM has full species/moveset freedom subject to campaign limits. Level 1–20 for both.

## Confirmed rules
- Ability modifier = floor((score − 10)/2), including negative odd scores. PB = min(6, 2 + floor((level − 1)/4)); valid levels 1–20. At 1/5/9/13/17 PB 2/3/4/5/6.
- Skills and saves: relevant ability modifier + PB times multiplier 0 (none), 1 (proficient), 2 (expert). Mutually exclusive state proposed; validate exact source mappings and passive perception before implementation.
- Party capacity = min(6, 3 + floor(earned distinct gym badges / 2)). Counts 0–1/2–3/4–5/6–8 yield 3/4/5/6. Badge revocation reduces capacity. Collection unlimited.
- Three move slots normally; fourth empty/locked until GM authorizes; revocable. No other species-specific move eligibility enforcement.
- Manual HP, PP, conditions, counters. Basic damage/use/restore/full restore, user supplies amount; no automatic damage or healing. New max: current = min(old current, new max), for HP and PP. Zero floor and max bounds P; exact temporary HP absorption, negative HP and any special resource exceptions O. No implicit full restore on level-up. New assigned move initial PP policy O (recommend max); preserve on reference edits.
- GM absolute replacement or relative adjustment; keep calculation and effective value, persist through progression/evolution/reference changes until explicitly removed. Player can see calculation breakdown of own records. One override per field/mode and no override carryover to unrelated replacement move P. Relative adjustments numerical, absolute may be typed dice expression. Review whether overridden PB/modifier cascades into dependent stats; avoid cycles/double application. GM overrides are not permission to break ownership, capacity or database integrity.

## Read-only source recheck (2026-12-04)
GM workbook ID `1esO_WvhyC92B2JAYN0n9RjZVkjjU110hZ_vczKsCbOU`. Read metadata and formulas in `Player Pokémon!A1:BY2`, `_Move Stat Options!A1:AJ2`, `_Combat Data!A1:Y4`, `Move Dex!A1:Z2`, `Pokedex!A1:Y2`. Profiled `_Combat Data!A2:K831` (830 named rows) for distinct modifier/purpose/mode/save/power and sentinel moves. This is a bounded source audit, not every formula cell or complete golden dataset. No changes. Earlier observed outputs and script behavior remain evidence to verify, not measured application results.

### Observed move calculation branches (legacy semantics, not independently adjudicated)
| Source | Behavior |
|---|---|
| `_Move Stat Options` A:AA + AC:AF | Parse Move Dex C/D comma-separated powers, trim/uppercase, select valid explicit choice; auto-select only single choice; unresolved multiple → Choose stat. Invalid selection yields empty. `Varies` text special. |
| `Player Pokémon` AH, AS, BD, BO | Attack mode `Auto` → Auto-hit; blank → em dash; unresolved/Varies → See text; else selected attribute modifier + capped PB. Blank move → blank. Multiple unresolved power gate precedes attack mode. |
| AI, AT, BE, BP | Damage dice from `_Combat Data` B:E at levels 1/5/10/17; modifier rule F, purpose G; selected stat mod and PB; see exact branches below. |
| AJ, AU, BF, BQ | Save type `_Combat Data` I; blank → em dash; unresolved/Varies → See text; else 8 + selected stat modifier + PB, display save attribute. |
| AK, AV, BG, BR | Effective type from Move Dex B; Revelation Dance uses primary Pokémon type, else secondary. |
| AF, AQ, BB, BM | Description substitutions `{dice}`, `{type}` lowercase, `{save}` save label + DC or generic phrase, `{shape}`; also literal `2 + MOVE typeless damage` and `2d8 + MOVE damage` substitutions. |
| AD, AO, AZ, BK | Range string + shape when present. |
| AG, AR, BC, BN | Reference PP from Move Dex F (not current PP). |

Damage branch as observed: if modifier rule `LEVEL`, base addition = level; if begins `MOVE`, base addition = selected attribute mod plus 5 or 10 for exact `MOVE + 5` or `MOVE + 10`; otherwise numeric value (fallback zero). Ordinary STAB = PB only if rule != `MOVE + STAB`, purpose exactly `damage`, and effective nonblank move type matches either Pokémon type. Explicit `MOVE + STAB` adds PB when effective type is nonblank **without checking type equality or dice purpose**. Do not conflate these branches. This is the actual observed formula; owner approved existing formulas generally, but this surprising branch must be explicitly reviewed before implementation. Damage expression is chosen dice with signed total, no +0. If no dice, Struggle displays `2 + selected mod` typeless; other moves display em dash. Existing formula can fall back to mod 0 for unresolved/Varies outside the multiple-choice gate; review whether to preserve or flag. Errors often display See text/blank/em dash; new app should surface unsupported metadata in import and not silently guess.

Profiled 830 rows: modifier rules blank, `0`, `LEVEL`, `MOVE`, `MOVE + 5`, `MOVE + 10`, `MOVE + STAB`. Dice purpose blank/damage/healing/reduction. Attack mode blank/Auto/Melee/Ranged. Save blank/cha/con/dex/int/str/wis. Power options single/multiple from six stats, `varies`, blank. `_Combat Data` J and Move Dex C/D may differ; effective selection formulas use C/D; validate both and report discrepancies. `_Combat Data` R:T row-dependent species ability formulas are not static move metadata; V:W species/min level separate domain, never use row alignment as join. Join by verified reference key. Source X:Y dice class/source.

Sentinel move data directly rechecked:
| Move | Dice L1 / L5 / L10 / L17 | Rule / purpose / mode | Powers |
|---|---|---|---|
| Absorb | 1d4 / 2d4 / 1d12 / 4d4 | MOVE / damage / Melee | STR, DEX |
| Accelerock | 1d4 / 1d6 / 1d10 / 1d12 | 0 / damage / Melee | DEX |
| Acid | 1d6 / 1d12 / 2d8 / 4d6 | MOVE / damage / save DEX, shape 30-foot cone | DEX |
| Tackle | 1d6 / 1d12 / 2d8 / 4d6 | MOVE / damage / Melee | STR, DEX |
| Thunder Shock | 1d6 / 1d12 / 2d8 / 4d6 | MOVE / damage / Ranged | STR, DEX |
| Revelation Dance | 2d8 / 2d10 / 3d10 / 4d12 | MOVE + STAB / damage / Melee | DEX, CHA |
| Struggle | no dice | blank rule / Ranged | STR, DEX |
| Cotton Guard | no metadata beyond name in profiled A:K | no dice | verify Move Dex |

At level 1 Electric Pokémon with DEX 12, no overrides: Tackle +3 / 1d6+1; Thunder Shock +3 / 1d6+3. At level 5 same inputs, Thunder Shock +4 / 1d12+4. These are calculated expected examples, not test results. At level 5 Acid with DEX 14: save DC 13 DEX, damage 1d12+2 if not Poison, 1d12+5 if Poison (given ordinary STAB). Verify against exported values. Level 20 cap resolves historical uncapped script PB outside allowed range; inspect actual script before audit sign-off.

## Engine design
Pure calculation routines with explicit typed inputs/outputs and breakdown, structured move metadata and known special handlers; no arbitrary evaluation. Return not-applicable vs unresolved vs value explicitly, not zeros for missing values. Standard and effective values separated. Shared server engine used by GM, individual sheets, party, previews, PDFs. GM can edit dice tiers/powers/modifier rule through controls and preview results (P). No browser-only duplicated formula. Move text not executed. Use source reference IDs, no name-only exception collisions for custom moves; map legacy name exceptions to explicit rule flags after audit. Exact override dependency order and formatting/placeholder behavior must be specified.

## Required audit gate before M4
Obtain read-only local source snapshots (including all populated decks), inventory all distinct formulas and cached values including trainer skills/saves/passives and hidden helper columns; compare each distinct normalized formula across all retained rows/slots; extract all reference metadata and actual formula outputs to fixtures with stable IDs; identify blanks, errors, unsupported metadata, custom moves and conflicts with 2024 baseline; confirm unusual explicit STAB, Varies, missing powers, save placeholders, fixed/level damage, healing/reduction, zero/negative results and manual override cascades with GM. Reconcile script PB and reference lookup behavior; do not invent values from examples. Record approved decisions and tests. This audit remains incomplete despite the 830-row metadata profile. No runtime rules implemented or tested.
