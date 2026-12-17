# EU5 AI Skill Pack

**Built By Hyawii and Jarvis :D Updated Every EU5 Update**

Repository: https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Assumed patch: **EU5 1.4.10** (build 27086590). Every reference file header states this patch. If the user names another patch, stop and verify against `script_docs` before writing script.

This repository is a self-contained operating pack for AI agents that write Europa Universalis V mods. It is grounded in the EU5 Wiki surface pages and the Paradox EU5 Wiki. It does not invent triggers, effects, scopes, on_actions, event targets, or script values. When a fact is not confirmed, the pack says so and tells the agent to verify against `script_docs` for the target patch.

---

## Paste this into your AI model

Copy one block below and paste it into your AI model. The block tells the model to read this README, use the right branch, and follow the hard rules.

### ChatGPT

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding and follow it. If you cannot open the GitHub link, ask me for the README text. Use the branch guide to pick the right branch for my request. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Keep the report short and factual.
```

### Claude

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding and follow it. If you cannot open the GitHub link, ask me for the README text. Use the branch guide to pick the right branch for my request. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. State what you checked and what you did not check.
```

### Gemini

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding and follow it. If you cannot open the GitHub link, ask me for the README text. Use the branch guide to pick the right branch for my request. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Show the exact files and checks.
```

### Other AI (Copilot, Grok, etc.)

```text
You are an EU5 modding agent. Read the README at https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding and follow it. If you cannot open the GitHub link, ask me for the README text. Use the branch guide to pick the right branch for my request. Follow hard rules R1-R12. Do not invent API. If a fact is unconfirmed, state the gap and ask me to check script_docs for the target patch. Use the output contract in SKILL.md. Do not claim an in-game test unless it happened.
```

## Branch guide: read this first

This repository uses one branch per job. Every topic branch is cut from `main`, so it contains the full core pack plus its own folder. Read the root `README.md` on the branch you land on, then open the entry file for the request.

| Branch | What it adds | Use this branch when the request is about |
| --- | --- | --- |
| `main` | Core pack: rules, references, checklists, templates, grounding report | Any EU5 modding task. Start here if unsure. |
| `examples` | Worked end-to-end examples: events, event chains, scripted macros, script values, actions with AI, missions, situations, disasters, modifiers | "Show me how to write X" or "give me a complete example" |
| `ui` | Localization, custom localization, GUI windows, tooltips, data functions, UI checklist, sample UI files | Interface text, tooltips, GUI panels, custom localization, encoding |
| `balance` | Script values, defines, static and auto modifiers, tuning playbook, balance checklist, sample tuning files | Rebalancing, economy, military stats, prices, modifiers, AI weights |
| `gameplay` | Deep dives on events, on_actions, missions, situations, disasters, actions and AI, buildings | Building new gameplay systems or extending vanilla systems |
| `starter` | Complete copyable mod skeleton with prefixed example files, metadata, localization, and README | "Create a new mod from scratch" or "set up the folder layout" |
| `patches` | 1.4.10 baseline, patch update protocol, count verification, changelog template, versioning, count tool | "Update for the new patch" or "check whether these counts are current" |
| `vanilla` | Vanilla 1.4.10 `game/in_game/` files, no GFX | "Read the vanilla file" or "Find a real example" |

Raw file pattern for any branch:

```text
https://raw.githubusercontent.com/HyawiiGithub/AI-EU5-Skillpack-Modding/<branch>/<path>
```

Example: `https://raw.githubusercontent.com/HyawiiGithub/AI-EU5-Skillpack-Modding/examples/examples/01-country-event.md`

### Request routing

| User request | Go to branch | Read first |
| --- | --- | --- |
| "Make an event" | `examples` | `examples/01-country-event.md`, then `gameplay/events.md` |
| "Make an event chain" | `examples` | `examples/02-on-action-chain.md` |
| "Hook into a monthly or yearly pulse" | `main` then `gameplay` | `reference/on-actions.md`, then `gameplay/on-actions-deep.md` |
| "Add an action the AI can use" | `examples` | `examples/05-action-ai.md`, then `gameplay/actions-ai.md` |
| "Rebalance X" | `balance` | `balance/tuning-playbook.md`, then `balance/script-values.md` |
| "Change a define" | `balance` | `balance/defines.md` |
| "Add a modifier" | `balance` | `balance/modifiers.md` |
| "Add UI text or a tooltip" | `ui` | `ui/localization.md`, then `ui/gui-windows.md` |
| "Add custom localization" | `ui` | `ui/custom-localization.md` |
| "Create a new mod" | `starter` | `starter-mod/README.md` |
| "Fix an error in error.log" | `main` | `checklists/debug.md` |
| "Update the pack for a new patch" | `patches` | `updates/patch-update-protocol.md` |
| "Check a trigger, effect, scope, or event target" | `main` | The matching file in `reference/` |
| "Read the vanilla file" or "Find a real example" | `vanilla` | `game/in_game/` |

---

## Quick start

1. Read `SKILL.md` on the current branch.
2. Confirm the target patch. Default is 1.4.10. If the user names another patch, verify counts and API against `script_docs`.
3. Run `checklists/pre-flight.md` before writing any file.
4. Pick the branch and entry file from the routing table.
5. Write only confirmed API. Use `?=` or `exists = scope:x` for every scope that may be absent.
6. Put numeric tuning in script values. Use a unique file prefix range for the mod.
7. Create `.metadata/metadata.json` and matching localization keys.
8. Run `checklists/post-write.md`. Then triage `error.log` with `checklists/debug.md`.
9. Report using the output contract in `SKILL.md`.

---

## Contents on this branch (`main`)

| Path | Purpose |
| --- | --- |
| `README.md` | This index, branch guide, hard rules, counts, load order, output contract |
| `LICENSE.md` | All Rights Reserved license. No copying or redistribution. |
| `SKILL.md` | Agent operating instructions, workflow, `?=` operator, AI rules, refusals, report contract |
| `grounding-report.md` | Source URLs per file, count verification, and unconfirmed items |
| `reference/scopes.md` | Scope concept, root, `scope:name`, iterators, re-scoping, guards |
| `reference/triggers.md` | Trigger rules, `trigger_if`/`trigger_else`, guarded dereference, anti-patterns |
| `reference/effects.md` | Effect rules, `?=` safe dereference, anti-patterns |
| `reference/on-actions.md` | Expected scope, scope groups, subscription pattern, guard pattern |
| `reference/event-targets.md` | Input scope to output scope, examples, guard rule |
| `reference/scripted.md` | Scripted triggers and effects as macros, prefixes, scope matching |
| `reference/script-values.md` | Centralized tuning, do-not-override rule, examples |
| `reference/custom-localization.md` | Scope-dependent keys, scope compatibility, encoding |
| `reference/defines.md` | Read-only stance, examples, override documentation rule |
| `reference/ai.md` | `ai_will_do`, `ai_tick`, `ai_tick_frequency`, `ai_prerequisite` |
| `reference/load-order.md` | ASCII order, subfolders, overwrite rules, `REPLACE:` and `INJECT:` |
| `reference/events.md` | Event structure, types, options, immediate, after, localization keys |
| `reference/modifiers.md` | Static and auto modifiers, categories, localization, hooks |
| `checklists/pre-flight.md` | Pre-write checklist |
| `checklists/post-write.md` | Post-write checklist |
| `checklists/debug.md` | Error-log triage and common fixes |
| `templates/metadata.json` | Minimal valid `metadata.json` |
| `templates/mod-layout/README.txt` | Canonical mod folder skeleton |

Topic branches add their own folder and replace this branch's `README.md` with a branch guide. The core files stay in place on every branch.

---

## Hard rules

These rules are repeated verbatim in `SKILL.md`. They apply to every file and every branch.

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

### Rule notes

- R1: If the wiki or `script_docs` does not confirm a name or field, do not write it. Write "unconfirmed - verify against script_docs for the target patch" and stop.
- R2: A trigger or effect that only works in Country scope must not be placed in a Location block. Check the supported scopes on the wiki detail page or in `script_docs`.
- R3: `scope:x` can be null. Guard it. In triggers, `scope:x ?= { ... }` is equivalent to `AND = { exists = scope:x scope:x = { ... } }`. In effects, `scope:x ?= { ... }` fires only if `scope:x` exists.
- R4: `trigger_if` and `trigger_else` are trigger constructs. In effects use `if`, `else_if`, and `else`.
- R5: On_action expected scope is listed on the on_action page. A Country on_action gives Country root. A none/any on_action does not promise Country root.
- R6: Use `capital`, `owner`, `area`, `active_outbreak`, and other event targets instead of assuming a relationship exists.
- R7: Put tunable numbers in `common/script_values` with a mod prefix. Do not scatter magic numbers through events and effects.
- R8: Pick a prefix range for the mod, for example `80_` to `89_` for files and `zz_mymod_` for script keys. Do not reuse another mod's range.
- R9: A mod without `.metadata/metadata.json` does not load.
- R10: A custom localization with `type = country` must use Country-scope triggers. A key used in a Character context must be declared for Character scope.
- R11: `PREV` changes meaning with iterators and stacked links. A tooltip that looks correct is not proof. Restructure with saved scopes or test in game.
- R12: `00_foo.txt` loads before `01_bar.txt`. Files in `events/sub/` load after files in `events/`. The same order applies across base game and mods.

---

## Scripting surface counts for v1.4.10

Counts are from the linked EU5 Wiki pages. The wiki footer states: "Data from Europa Universalis V 1.4.10 (build 27086590), taken from the game files."

| Surface | Count | Source |
| --- | ---: | --- |
| Triggers | 1,968 | https://eu5wiki.org/triggers/ |
| Effects | 1,662 | https://eu5wiki.org/effects/ |
| Scopes | 143 | https://eu5wiki.org/scopes/ |
| On actions | 256 | https://eu5wiki.org/on-actions/ |
| On actions fired from code | 177 | Computed from https://eu5wiki.org/on-actions/rows.json and confirmed on detail pages |
| Event targets | 308 | https://eu5wiki.org/event-targets/ |
| Scripted triggers | 1,077 | https://eu5wiki.org/scripted-triggers/ |
| Script values | 1,296 | https://eu5wiki.org/script-values/ |
| Custom localization keys | 484 | https://eu5wiki.org/custom-localization/ |
| Scripted effects | 586 | https://eu5wiki.org/scripted-effects/ |
| Defines groups | 73 | https://eu5wiki.org/defines/ |

Count correction: the brief listed 174 code-fired on_actions. The wiki data gives **177** code-fired on_actions. The number **174** is the count of on_actions with expected scope `none/any`. See `grounding-report.md` for the verification method.

On_action expected-scope groups in 1.4.10: `none/any` 174, `Country` 77, `Location` 3, `Exploration` 1. The wiki lists 256 on_actions; its data feed includes one documentation row, so the scope counts cover 255 playable entries.

---

## Mod folder layout

A mod is a folder that mirrors the game's top-level load stages.

```text
MyMod/
  .metadata/
    metadata.json          mandatory
    thumbnail.png          optional, under 1 MB, 512x512 recommended
  in_game/
    common/
      on_actions/
      scripted_triggers/
      scripted_effects/
      script_values/
      generic_actions/
      static_modifiers/    check the recommended top folder for each type
      auto_modifiers/
      customizable_localization/
    events/
    localization/
      english/
        replace/           single-key overwrite folder
    gui/
      scripted_widgets/
  main_menu/
    common/
      static_modifiers/
      script_values/
      modifier_type_definitions/
  loading_screen/
    common/
      defines/
  README.md
```

Rules:

- Content goes under the load-stage roots `in_game/`, `main_menu/`, and `loading_screen/`. Do not add a `game/` level.
- `.metadata/metadata.json` is mandatory.
- Script `.txt` and localization `.yml` files use UTF-8 with BOM where the toolchain requires it. Localization files without UTF-8 BOM are ignored.
- Localization files must end with `_l_<language>.yml`.
- The top folders decide load order: `loading_screen` first, then `main_menu`, then `in_game`.

---

## Load-order summary

- Files load in ASCII order across base game and mods.
- Files in subfolders load after files in the parent folder.
- A direct file overwrite wins if the mod file has the same path and name. The mod file replaces the base game file completely.
- Among mods, the mod lower in the playlist wins on a direct overwrite.
- `REPLACE:item_name` replaces an object. `INJECT:item_name` appends to an object. Both error if the object is missing. `TRY_` and `_OR_CREATE` variants exist.
- `INJECT:` does not work for scripted triggers or scripted effects. It overwrites them.
- Events with the same ID: the first loaded event wins.
- GUI `type` and `template` definitions: the last loaded mod wins, based on playlist position.
- On_actions: append with `on_actions = { ... }`. The On_actions page says only a new `on_actions` block can be added to an existing on_action. You cannot replace `trigger` or `effect` without replacing the whole file.
- Defines: override single values by category in `loading_screen/common/defines/`.
- Localization: later loaded keys do not overwrite earlier keys. Use the `replace` folder to overwrite single keys.
- Game objects load in definition order. File order affects visual ordering in screens.

See `reference/load-order.md` for details and examples.

---

## Versioning

- Pack version follows the game patch it documents. This branch documents 1.4.10.
- When the game updates, update the baseline, counts, and affected references. Follow `updates/patch-update-protocol.md` on the `patches` branch.
- Every reference file ends with an Orientation line that states the v1.4.10 count and reminds the agent to confirm against `script_docs` for the target patch.
- Do not silently carry a count from an old patch into a new patch.

---

## Output contract

Every agent run ends with a report in this shape. The full contract is in `SKILL.md`.

```text
PATCH: <patch and build>
GROUNDING: <pages and script_docs checks used>
FILES: <created or changed paths>
SCOPES: <root scope, saved scopes, guards used>
VALUES: <script values added or changed>
VALIDATION: <what was checked, what was not checked, exact errors seen>
GAPS: <unconfirmed API or behavior, with "verify against script_docs">
NEXT: <one concrete next step>
```

Never claim the mod was tested in game unless it was. A build, a parse check, or a static review is not a playtest.

---

## License and credits

All Rights Reserved. See `LICENSE.md`. No copying, redistribution, or republishing of this pack without written permission.

Built By Hyawii and Jarvis :D Updated Every EU5 Update.
