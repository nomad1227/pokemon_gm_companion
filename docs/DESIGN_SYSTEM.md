# Design system and user experience

Approved direction: separate visual identities, shared components. GM laptop-first black and Gengar-purple, neutral/utilitarian; player mobile/tablet-first Pokémon-themed. Digital sheets independent of printable design. Do not recreate any game's exact layout. Inspiration D&D Beyond and UniversalCharacterSheet; not clones. All runtime fonts/icons/assets local, accessible, no external CDN.

## Proposed visual tokens (not final)
| Token | GM | Player |
|---|---|---|
| Background | #111014 | #EDF1F5 |
| Surface | #211D29 | #FFFFFF |
| Primary | #794BA8 | #C9343E |
| Secondary | #493365 | #3475A8 |
| Accent | #B58BDF | #EBC44D |
| Text | #F1EDF6 | #253348 |

Use CSS custom properties, shared buttons, inputs, cards, tabs, tables, forms, resource bars, type labels, alerts, edit dialogs and empty/error states. Verify contrast (including type-specific colors), focus, labels, keyboard support, touch targets and reduced motion. Color must not be sole information carrier. Typography, exact spacing, responsive breakpoints and tokens are P. No decorative assets required for GM usability. Player artwork custom > species default.

## Navigation and views
GM sidebar proposed: Dashboard, Players, Player Pokémon, Pokédex (abilities), Move Dex, Badges, Settings (imports, backups, history). Dense searchable/filterable tables, record detail/edit forms, custom definition editing, assign/transfer/archival, significant history, fixed badges and overrides. Django admin is maintenance utility, not substitute for required custom GM experience.

Player bottom navigation proposed: Trainer (default), Current Party, Pokémon Collection, Badges; settings via header; character switcher for multiple GM-created trainers. Switch changes trainer context across pages, verify ownership server-side. If no trainer show clear empty state; one trainer no unnecessary chooser. Trainer tabs proposed Stats, Skills, Features, Inventory, Profile; Pokémon Stats (default), Moves, Abilities, Items, Notes. Identity, portrait, level and vitals persist above tab content where practical. Stats includes scores/mods, PB, HP/max/temp, AC, movement, hit die, inspiration/passive perception where applicable, conditions. Skills/saves show P/E states and breakdown. Profile includes demographics, region/hometown, background/alignment, personality/ideals/bonds/flaws/goals, notes, manual seen/caught. Inventory free entry, currency, quantities. Pokémon includes species/nickname/types/sex/nature/size, skills/saves, feats/passives, assigned ability, moves with attack/damage/DC/range/time/duration/PP/full descriptions, held item, Poké Ball/member since and notes. GM fields read-only to player except authorization.

Current Party preserves detailed existing spreadsheet gameplay view, not compact links only: ordered panels with portraits, HP/temp, AC, level/types, speed, six stats/mods, skills/saves, ability text, full moves and descriptions/PP, battle notes/conditions; direct HP/PP/condition editing. Locked slots indicate 2/4/6 badges; never duplicate record. Phone stacked detailed panels; tablet multiple columns where readable; no forced collapse that hides required functionality. Collection artwork card grid, owned records only, indicate active status; search/filter optional P. Badge page fixed eight, earned artwork/capacity. Individual sheets accessible from collection/party.

## Interaction contract
Gameplay edits autosave as they occur (damage/use/restore, HP/PP, conditions, quantities, currency, party and manual counters). Permanent character edits require explicit Edit mode; Save/Cancel proposed; permission-aware controls. Confirm destructive actions and capacity revocations. Clear saving/saved/failed/stale indicators, prevent double submits, no optimistic confirmation before server commit; poll updates without disrupting edits, preserve focus/drafts. Separate current/max fields; no automated adjudication. Calculation breakdown expandable, show effective and standard values where overridden without private notes. GM administrative forms can use explicit save.

## Print experience (post-MVP)
Both roles, own records for players. Four modes: trainer, individual Pokémon, trainer+active party, trainer+collection; combined PDFs ordered consistently (order P). Selective sections/fields, remember per-user/template. Proposed Reference (stable stats, leave changing resources blank), Complete (current snapshot), Blank, Custom presets. Original two US Letter portrait SVG trainer designs retained, future Pokémon template pending. Parchment visual identity print only. Populate copies, not masters. Prefer exact fonts/layout and original art; continuation pages optional, warn overflow, never silently truncate. Map uncategorized digital inventory to fixed print categories by explicit export selection or continuation (O; no mandatory digital categories). Preview missing fields, long names, images and overflow. Inkscape CLI candidate, not selected. Printable template field positions and font fidelity require tests.
