# EU5 AI Skill Pack - Examples Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `examples` branch. This branch contains the full core pack from `main` plus the `examples/` folder with complete worked examples.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Open `examples/README.md` to pick the example that matches the request.
3. Copy the pattern, replace `zz_mymod_` with your mod prefix, and run `checklists/pre-flight.md` and `checklists/post-write.md`.

## What this branch adds

| Path | Example |
| --- | --- |
| `examples/README.md` | Index and how to use the examples |
| `examples/01-country-event.md` | Country event with trigger, immediate, options, after, localization |
| `examples/02-on-action-chain.md` | Monthly on_action subscription that fires an event |
| `examples/03-scripted-macros.md` | Scripted trigger and effect with arguments and inline macros |
| `examples/04-script-values.md` | Named values, formulas, conditionals, iterators, AI weights |
| `examples/05-action-ai.md` | Generic action with AI fields and localization |
| `examples/06-mission.md` | Mission with tasks, select trigger, and completion rewards |
| `examples/07-situation.md` | Situation with monthly effects, map color, and event category |
| `examples/08-disaster.md` | Disaster with modifier, monthly effects, and end condition |
| `examples/09-modifier-and-localization.md` | Static modifier, auto modifier, and localization keys |

## Paste this into your AI model

Copy one block below and paste it into your AI model. The block tells the model to read this README, use the right branch, and follow the hard rules.

### ChatGPT

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/examples and follow it. If you cannot open the GitHub link, ask me for the README text. Use the examples branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Keep the report short and factual.
```

### Claude

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/examples and follow it. If you cannot open the GitHub link, ask me for the README text. Use the examples branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. State what you checked and what you did not check.
```

### Gemini

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/examples and follow it. If you cannot open the GitHub link, ask me for the README text. Use the examples branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Show the exact files and checks.
```

### Other AI (Copilot, Grok, etc.)

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/examples and follow it. If you cannot open the GitHub link, ask me for the README text. Use the examples branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Do not claim an in-game test unless it happened.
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
