# Pre-Flight Checklist

Patch: EU5 1.4.10 (build 27086590).

Run this checklist before writing any file. Do not skip an item. If an item cannot be answered, stop and report the gap.

## 1. Patch

- [ ] Target patch is confirmed. Default is 1.4.10 (build 27086590).
- [ ] If the user named another patch, the pack counts are marked as 1.4.10 only and the agent will verify against `script_docs`.
- [ ] The build number is recorded for the report.

## 2. Grounding

- [ ] The request is mapped to surfaces: triggers, effects, scopes, on_actions, event targets, scripted triggers, scripted effects, script values, custom localization, defines, GUI, localization.
- [ ] Each surface has a matching file in `reference/` or a topic branch folder.
- [ ] Each named trigger, effect, scope, on_action, event target, or script value is confirmed on a linked wiki page or in `script_docs`.
- [ ] Anything not confirmed is marked "unconfirmed - verify against script_docs for the target patch".

## 3. API confirmation

- [ ] Every trigger has a confirmed name and supported scope.
- [ ] Every effect has a confirmed name and supported scope.
- [ ] Every on_action has a confirmed expected scope.
- [ ] Every event target has a confirmed input scope and output scope.
- [ ] Every field name is confirmed. Watch for conflicts such as `name =` vs `modifier =` on modifier effects.
- [ ] No API is copied from another Paradox game or from memory.

## 4. File list

- [ ] Every file to create or change is listed with its full path.
- [ ] Each file is under the correct load stage: `in_game/`, `main_menu/`, or `loading_screen/`.
- [ ] No base game file is edited directly.
- [ ] The overwrite strategy is chosen: new file, direct overwrite, `REPLACE:`, `INJECT:`, or `TRY_` variant.
- [ ] The overwrite strategy is safe for events, scripted triggers, scripted effects, GUI, on_actions, defines, and localization.

## 5. Prefixes

- [ ] A unique file prefix range is chosen, for example `80_` to `89_`.
- [ ] A unique script key prefix is chosen, for example `zz_mymod_`.
- [ ] Scripted trigger and effect names use the prefix.
- [ ] Saved scope names use the prefix.
- [ ] Script value names use the prefix.
- [ ] Event namespace uses the prefix.
- [ ] Localization keys use the prefix.
- [ ] Modifier keys use the prefix.
- [ ] Custom localization keys use the prefix.

## 6. Scopes

- [ ] The root scope of every event, on_action, action, mission, situation, and disaster is known.
- [ ] Every trigger and effect is valid in its current scope.
- [ ] Every re-scope uses a confirmed scope link or event target.
- [ ] Every iterator uses the correct prefix: `any_` for triggers, `every_`/`ordered_`/`random_` for effects.
- [ ] `random_` is not used inside a script value.
- [ ] `PREV` is not used through an iterator without a saved scope or a test.

## 7. Guards

- [ ] Every `scope:x` that may be absent is guarded with `exists = scope:x` or `?=`.
- [ ] Every event target that may be null is guarded: `capital`, `owner`, `area`, `active_outbreak`, and others.
- [ ] Every optional on_action scope is guarded.
- [ ] Every saved scope is guarded at the point of use.
- [ ] Comparison caveat is handled: `a ?= b` checks only the left side.

## 8. Script values

- [ ] Every tunable number is assigned to a named script value.
- [ ] No base game script value is overridden.
- [ ] The script value is calculated in the intended scope.
- [ ] The formula order is left to right and top to bottom.
- [ ] The formula does not use `random_`.
- [ ] The formula does not loop.
- [ ] The value has at most 5 decimal places.

## 9. Metadata

- [ ] `.metadata/metadata.json` exists for a new mod.
- [ ] `name`, `id`, `version`, `supported_game_version`, `short_description`, `tags`, `relationships`, and `game_custom_data` are present.
- [ ] `supported_game_version` matches the target patch.
- [ ] The JSON is valid.
- [ ] `thumbnail.png` is under 1 MB and 512x512 if included.

## 10. Localization

- [ ] Every event title, description, option, and tooltip key is defined.
- [ ] Every modifier name and description key is defined.
- [ ] Every custom localization `localization_key` is defined.
- [ ] Every localization key matches its declared scope.
- [ ] Localization files end with `_l_<language>.yml`.
- [ ] Localization files use UTF-8 with BOM.
- [ ] Script files use UTF-8 with BOM where required.
- [ ] No em dash or en dash is used in pack text. Use a hyphen or a colon.

## 11. AI

- [ ] `ai_prerequisite` holds hard requirements.
- [ ] `ai_tick` is `daily`, `monthly`, or `never`.
- [ ] `ai_tick_frequency` is a script value or a confirmed value.
- [ ] `ai_will_do` is a weight, not a boolean gate.
- [ ] Player-only actions use `ai_tick = never` or a confirmed equivalent.

## 12. Stop conditions

Stop and report if:

- A required API element is unconfirmed.
- A scope cannot be confirmed.
- A field name conflicts between sources and `script_docs` is not available.
- The request requires editing a base game file directly.
- The request requires removing a hook modifier.
- The request requires overriding a base script value or define without documentation.
- The request requires copying content from another mod or from this pack into a public repository.
