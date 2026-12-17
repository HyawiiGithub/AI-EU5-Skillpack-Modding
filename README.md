# EU5 AI Skill Pack - Gameplay Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `gameplay` branch. This branch contains the full core pack from `main` plus the `gameplay/` folder for events, on_actions, missions, situations, disasters, actions, and buildings.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Open `gameplay/README.md` to pick the guide for the request.
3. Use the core reference files for triggers, effects, scopes, and event targets.
4. Run `checklists/pre-flight.md` and `checklists/post-write.md` before reporting.

## What this branch adds

| Path | Purpose |
| --- | --- |
| `gameplay/README.md` | Gameplay index and routing |
| `gameplay/events.md` | Event structure, types, options, AI, dynamic historical events |
| `gameplay/on-actions-deep.md` | Expected scope, subscription, concurrency, delays, fallbacks |
| `gameplay/missions.md` | Mission and task structure, select triggers, rewards |
| `gameplay/situations.md` | Situation structure, monthly effects, map mode, GUI, events |
| `gameplay/disasters.md` | Disaster structure, modifier, monthly effects, GUI, events |
| `gameplay/actions-ai.md` | Action types, common fields, AI, automation, price, cooldown |
| `gameplay/buildings.md` | Building structure, modifiers, production methods, AI fields |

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
