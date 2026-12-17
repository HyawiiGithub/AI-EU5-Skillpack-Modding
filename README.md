# EU5 AI Skill Pack - Starter Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `starter` branch. This branch contains the full core pack from `main` plus a copyable mod skeleton in `starter-mod/`.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Open `starter-mod/README.md` for the copy steps and file list.
3. Copy `starter-mod/` to your mod folder.
4. Replace `my_mod` and `zz_mymod` with your own unique prefix.
5. Run `checklists/pre-flight.md` and `checklists/post-write.md` before reporting.

## What this branch adds

| Path | Purpose |
| --- | --- |
| `starter-mod/README.md` | Copy steps, file list, prefix rules, test status |
| `starter-mod/.metadata/metadata.json` | Minimal valid metadata |
| `starter-mod/in_game/common/on_actions/zz_mymod_on_actions.txt` | Monthly pulse subscription |
| `starter-mod/in_game/common/scripted_triggers/zz_mymod_triggers.txt` | Scripted trigger sample |
| `starter-mod/in_game/common/scripted_effects/zz_mymod_effects.txt` | Scripted effect sample |
| `starter-mod/in_game/common/script_values/zz_mymod_values.txt` | Script value sample |
| `starter-mod/in_game/common/generic_actions/zz_mymod_actions.txt` | Action with AI sample |
| `starter-mod/in_game/common/customizable_localization/zz_mymod_custom_loc.txt` | Custom localization sample |
| `starter-mod/in_game/events/zz_mymod_events.txt` | Country event sample |
| `starter-mod/in_game/localization/english/zz_mymod_l_english.yml` | Localization sample |
| `starter-mod/main_menu/common/static_modifiers/zz_mymod_static_modifiers.txt` | Static modifier sample |

## Paste this into your AI model

Copy one block below and paste it into your AI model. The block tells the model to read this README, use the right branch, and follow the hard rules.

### ChatGPT

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/starter and follow it. If you cannot open the GitHub link, ask me for the README text. Use the starter branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Keep the report short and factual.
```

### Claude

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/starter and follow it. If you cannot open the GitHub link, ask me for the README text. Use the starter branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. State what you checked and what you did not check.
```

### Gemini

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/starter and follow it. If you cannot open the GitHub link, ask me for the README text. Use the starter branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Show the exact files and checks.
```

### Other AI (Copilot, Grok, etc.)

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/starter and follow it. If you cannot open the GitHub link, ask me for the README text. Use the starter branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Do not claim an in-game test unless it happened.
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

## License

All Rights Reserved. See `LICENSE.md`. No copying or redistribution without written permission.
