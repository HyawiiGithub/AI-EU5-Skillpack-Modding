# EU5 AI Skill Pack - UI Branch

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590).

You are on the `ui` branch. This branch contains the full core pack from `main` plus the `ui/` folder for localization, custom localization, GUI windows, tooltips, and data functions.

## Start here

1. Read `SKILL.md` for the workflow and hard rules.
2. Open `ui/README.md` to pick the guide for the request.
3. Use the sample files in `ui/examples/` as copyable starting points.
4. Run `ui/ui-checklist.md` before reporting.

## What this branch adds

| Path | Purpose |
| --- | --- |
| `ui/README.md` | UI index and routing |
| `ui/localization.md` | Localization files, formatting, icons, data functions, replace folder |
| `ui/custom-localization.md` | Scope-dependent keys and custom localization |
| `ui/gui-windows.md` | Templates, types, windows, scripted widgets, toggles, tooltips, progress bars, action buttons |
| `ui/gui-datacontext.md` | Data functions, dot chaining, scope context, tooltip templates |
| `ui/ui-checklist.md` | UI pre-write and post-write checks |
| `ui/examples/customizable_localization/zz_mymod_custom_loc.txt` | Custom localization sample |
| `ui/examples/localization/english/zz_mymod_l_english.yml` | Localization sample |
| `ui/examples/gui-fragments.gui` | Window, type, tooltip, progress bar, action button samples |
| `ui/examples/scripted_widgets/zz_mymod_windows.txt` | Scripted widget mapping sample |
| `ui/examples/scripted_guis/zz_mymod_scripted_guis.txt` | Scripted GUI definition sample |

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
