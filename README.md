# EU5 AI Skill Pack - Vanilla Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `vanilla` branch. This branch contains the full core pack from `main` plus the vanilla EU5 1.4.10 `game/in_game/` files for modding reference. All `gfx/` pictures are excluded except two example files in `game/in_game/gfx/`.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Use `VANILLA-INDEX.md`, `VANILLA-EVENTS-INDEX.md`, and `VANILLA-GUI-INDEX.md` for the main script folders. Use `VANILLA-SETUP-INDEX.md`, `VANILLA-MAP-DATA-INDEX.md`, `VANILLA-LOCALIZATION-INDEX.md`, `VANILLA-CONTENT-SOURCE-INDEX.md`, and `VANILLA-FONTS-INDEX.md` for the remaining folders. Use `game/in_game/` as the vanilla reference for field names, block shapes, and load order.
3. Do not copy whole vanilla files into a mod. Use `REPLACE:` or `INJECT:` and only the keys you need.
4. Confirm every API name against `script_docs` for the target patch before writing script.
5. Run `checklists/pre-flight.md` and `checklists/post-write.md` before reporting.

## What this branch adds

The branch contains 2,906 vanilla text files, about 43 MB.

| Path | Files | Purpose |
| --- | --- | --- |
| `VANILLA-INDEX.md` | 1 | Index of all `game/in_game/common/` subfolders with file counts |
| `VANILLA-EVENTS-INDEX.md` | 1 | Index of all `game/in_game/events/` subfolders with file counts |
| `VANILLA-GUI-INDEX.md` | 1 | Index of all `game/in_game/gui/` subfolders with file counts |
| `VANILLA-SETUP-INDEX.md` | 1 | Index of all `game/in_game/setup/` files |
| `VANILLA-MAP-DATA-INDEX.md` | 1 | Index of all `game/in_game/map_data/` files |
| `VANILLA-LOCALIZATION-INDEX.md` | 1 | Index of all `game/in_game/localization/` files |
| `VANILLA-CONTENT-SOURCE-INDEX.md` | 1 | Index of all `game/in_game/content_source/` files |
| `VANILLA-FONTS-INDEX.md` | 1 | Index of all `game/in_game/fonts/` files |
| `game/in_game/common/` | 2,034 | Vanilla script definitions: on_actions, scripted triggers and effects, script values, missions, situations, modifiers, actions, and more |
| `game/in_game/events/` | 373 | Vanilla event scripts |
| `game/in_game/gui/` | 430 | Vanilla GUI definitions |
| `game/in_game/setup/` | 46 | Vanilla country and start setup data |
| `game/in_game/localization/` | 11 | Vanilla in-game localization files |
| `game/in_game/map_data/` | 7 | Vanilla map and location data |
| `game/in_game/content_source/` | 2 | Vanilla content source data |
| `game/in_game/fonts/` | 1 | Vanilla font descriptor |
| `game/in_game/gui_validation_settings.json` | 1 | Vanilla GUI validation settings |
| `game/in_game/terrain_decals.json` | 1 | Vanilla terrain decals data |
| `game/in_game/gfx/example_0byte.png` | 1 | 0 byte picture name example |
| `game/in_game/gfx/example_picture.png` | 1 | Small valid picture example |

## What is excluded

- All `gfx/` pictures are excluded except the two example files above. Pictures are binary and the AI cannot read them.
- 14 `.png` files outside `gfx/` and `map_data/nodes.dat` (10.67 MB binary) are excluded.
- Any other binary file is excluded by extension or by a NUL byte check.
- The rest of the game install is not included. This branch only mirrors `game/in_game/`.

## How to use the vanilla files

- Read only the files that match the system in the request. Do not dump large files into the context.
- Use vanilla files to confirm exact field names and block shapes before you write a mod file.
- Vanilla files are reference data. They are not a license to copy content.
- If a vanilla file conflicts with `script_docs` or a wiki page, say so and verify against the target patch.

## Paste this into your AI model

Copy one block below and paste it into your AI model. The block tells the model to read this README, use the `vanilla` branch, and follow the hard rules.

### ChatGPT

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/vanilla and follow it. If you cannot open the GitHub link, ask me for the README text. Use the vanilla branch. Use game/in_game/ as the vanilla reference. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Keep the report short and factual.
```

### Claude

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/vanilla and follow it. If you cannot open the GitHub link, ask me for the README text. Use the vanilla branch. Use game/in_game/ as the vanilla reference. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. State what you checked and what you did not check.
```

### Gemini

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/vanilla and follow it. If you cannot open the GitHub link, ask me for the README text. Use the vanilla branch. Use game/in_game/ as the vanilla reference. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Show the exact files and checks.
```

### Other AI (Copilot, Grok, etc.)

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/vanilla and follow it. If you cannot open the GitHub link, ask me for the README text. Use the vanilla branch. Use game/in_game/ as the vanilla reference. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Do not claim an in-game test unless it happened.
```

## Branch guide

| Branch | What it adds | Use when the request is about |
| --- | --- | --- |
| `main` | Core pack | Any task. Start here if unsure. |
| `examples` | Worked examples | "Show me how to write X" |
| `ui` | Localization, custom localization, GUI, tooltips | Interface text and panels |
| `balance` | Script values, defines, modifiers, tuning | Rebalancing and economy |
| `gameplay` | Events, on_actions, missions, situations, disasters, actions, buildings | New gameplay systems |
| `starter` | Copyable mod skeleton | "Create a new mod" |
| `patches` | Patch update protocol and count tool | "Update for the new patch" |
| `vanilla` | Vanilla 1.4.10 `game/in_game/` files, no GFX | "Read the vanilla file" or "Find a real example" |

## Hard rules

R1  Never use an unconfirmed API element. State the gap instead.
R2  Every trigger/effect/on_action declares a compatible scope.
R3  Guard every scope:x that may be absent with `exists = scope:x` or `?=`.
R4  `trigger_if` only inside trigger blocks; add `trigger_else` if needed.
R5  Check on_action expected scope before subscribing.
R6  Use event targets for relationships (e.g. `capital`), not assumptions.
R7  Numeric tuning goes in script values.
R8  Unique file prefix range (e.g. 80_, 90_) per mod.
R9  Always create .metadata/metadata.json.
R10 Localization keys must match their declared scope.
R11 Do not treat PREV tooltips as correctness signals with iterators.
R12 Files load in ASCII order; subfolder files load after parent-folder files.

## Core files on this branch

`README.md`, `LICENSE.md`, `SKILL.md`, `grounding-report.md`, `reference/`, `checklists/`, `templates/`.

## License and credits

All Rights Reserved for this pack. See `LICENSE.md`. No copying or redistribution of this pack without written permission.

The vanilla files under `game/in_game/` are from Europa Universalis V and remain the property of Paradox Interactive AB. They are included here for modding reference only.
