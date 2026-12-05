# Project overview

## Purpose
Pokémon GM Companion replaces relevant operations of an established Google Sheets ecosystem for one homebrew Pokémon tabletop campaign. It is a reference and character-management tool for physical play, not a VTT. Pokémon 5e (2024) is the baseline; explicit campaign rulings and approved existing formulas take precedence. Rules primarily reside in GM knowledge; don't assume a comprehensive written rulebook. One GM and three current player accounts; each account may own multiple trainers. The GM creates trainers and Pokémon. Existing spreadsheets are largely feature-complete and satisfactory; preserve retained functionality, not spreadsheet implementation artifacts.

## Target experience
GM on a laptop: black/Gengar-purple neutral utilitarian administration. Players on phones/tablets: Pokémon-inspired, touch-first tabbed trainer and Pokémon sheets, detailed Current Party and collection cards. Trainer is default landing page; Pokémon Stats default tab. Separate paper designs are exclusively printable; digital layout is independent. Obsidian narrative vault remains separate. Existing original two trainer SVGs retained; Pokémon printable template still in development.

## Approved stack
Python; Django 5.2 LTS (supported patch release at build time); Django ORM/migrations/templates; SQLite; HTML5, HTMX, limited vanilla JS, custom CSS; local filesystem artwork; Gunicorn; pip and virtual environments; Git and private GitHub; VS Code + Codex; Django test framework + Python Playwright. Modular monolith; no required Node.js or Docker. No OpenAI API dependency. Initial Linux Mint laptop server, portable to Fedora/mainstream Linux. Browser clients over LAN, no internet required during play; remote access not initially needed. No required paid services; existing ChatGPT Plus subscription, electricity, hardware and optional storage excluded from cost estimate. Verify version compatibility and support at implementation, not pinned yet.

## Release boundaries
Playable MVP: accounts/permissions, multiple trainers, imported reference data, GM administration, trainer and Pokémon sheets, rules and overrides, party/collection/badges, inventory and artwork, manual resource tracking, polling, backups, local hosting, tested migration rehearsal and mock play. After MVP: formal player-completed evolution authorization, printable exports, then final migration/cutover after acceptance. GM manual species change may be supported earlier; exact evolution changes require review. Original spreadsheets remain unchanged even after cutover.

## Exclusions
Weather, Battle Control Deck, initiative, NPC Dex, Trophy Case, VTT, dice rolling, automated combat/condition effects, automated XP, enforced standard species minimum levels and learnsets, player browsing full reference databases, access to another account's records, spreadsheet synchronization, multi-campaign support. Guided progression, remote access, PWA, offline client without LAN, Obsidian integration and startup shortcut are optional or deferred, not commitments.

## Status
All 17 foundational planning stages approved in principle; detailed technical gates remain open. A Git repository and development foundation exist, and the owner has formally approved Milestone 1. See PROGRESS for actual implementation status; M2 is authorized and in progress; later milestones, live deployment and campaign migration remain unauthorized. Read PROGRESS and AGENTS before any work.
