# EU5 AI Skill Pack - Patches Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `patches` branch. This branch contains the full core pack from `main` plus the `updates/` folder and `tools/` folder for patch tracking and count verification.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Open `updates/README.md` to pick the guide for the request.
3. Use `updates/patch-update-protocol.md` when the game updates.
4. Use `tools/count_surfaces.py` to check the current counts.
5. Use `tools/build_vanilla_indexes.py` to refresh the vanilla branch indexes.
6. Update the baseline and every affected reference file.

## What this branch adds

| Path | Purpose |
| --- | --- |
| `updates/README.md` | Patch tracking index and routing |
| `updates/1.4.10-baseline.md` | 1.4.10 baseline, counts, scope groups, source URLs |
| `updates/patch-update-protocol.md` | Step-by-step update procedure for a new patch |
| `updates/count-verification.md` | How to verify counts and decode the on_action rows data |
| `updates/changelog-template.md` | Changelog template and 1.4.10 example |
| `updates/versioning.md` | Pack versioning and branch versioning |
| `tools/count_surfaces.py` | Fetches the wiki rows data and prints counts |
| `tools/build_vanilla_indexes.py` | Regenerates the vanilla branch index files from a game install |
| `.github/workflows/count-surfaces.yml` | Runs the count check on pushes and pull requests |

## Paste this into your AI model

Copy one block below and paste it into your AI model. The block tells the model to read this README, use the right branch, and follow the hard rules.

### ChatGPT

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/patches and follow it. If you cannot open the GitHub link, ask me for the README text. Use the patches branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Keep the report short and factual.
```

### Claude

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/patches and follow it. If you cannot open the GitHub link, ask me for the README text. Use the patches branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. State what you checked and what you did not check.
```

### Gemini

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/patches and follow it. If you cannot open the GitHub link, ask me for the README text. Use the patches branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Show the exact files and checks.
```

### Other AI (Copilot, Grok, etc.)

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding/tree/patches and follow it. If you cannot open the GitHub link, ask me for the README text. Use the patches branch. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Do not claim an in-game test unless it happened.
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
