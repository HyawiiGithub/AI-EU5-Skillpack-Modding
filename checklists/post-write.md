# Post-Write Checklist

Patch: EU5 1.4.10 (build 27086590).

Run this checklist after writing files and before reporting. Check every file, not only the changed lines.

## 1. Metadata

- [ ] `.metadata/metadata.json` exists.
- [ ] JSON parses without errors.
- [ ] `name`, `id`, `version`, `supported_game_version`, `short_description`, `tags`, `relationships`, and `game_custom_data` are present.
- [ ] `supported_game_version` matches the target patch.
- [ ] `id` uses lowercase letters, digits, and underscores only.
- [ ] `thumbnail.png` is under 1 MB and 512x512 if present.

## 2. Load-stage folders

- [ ] Every file is under `in_game/`, `main_menu/`, or `loading_screen/`.
- [ ] No file is under a `game/` folder.
- [ ] Defines are under `loading_screen/common/defines/`.
- [ ] Static modifiers are under the correct top folder for the target patch.
- [ ] Script values are under the correct top folder for the target patch.
- [ ] GUI files are under `<top_folder>/gui/`.
- [ ] Scripted widgets are under `<top_folder>/gui/scripted_widgets/`.

## 3. Prefixes

- [ ] File names use the mod prefix range.
- [ ] Scripted trigger and effect names use the mod prefix.
- [ ] Saved scope names use the mod prefix.
- [ ] Script value names use the mod prefix.
- [ ] Event namespace and IDs use the mod prefix.
- [ ] Localization keys use the mod prefix.
- [ ] Modifier keys use the mod prefix.
- [ ] Custom localization keys use the mod prefix.
- [ ] No vanilla name is reused.

## 4. Trigger and effect placement

- [ ] `trigger_if` and `trigger_else` appear only in trigger blocks.
- [ ] `if`, `else_if`, and `else` appear only in effect blocks.
- [ ] No effect appears inside a trigger block.
- [ ] No trigger appears inside an effect block unless it is inside a `limit` or a trigger field.
- [ ] Every `if` and `else_if` has a `limit`.
- [ ] `else` has no `limit`.
- [ ] Every trigger and effect is valid in its current scope.

## 5. Guards

- [ ] Every `scope:x` that may be absent has `exists = scope:x` or `?=`.
- [ ] Every event target that may be null is guarded.
- [ ] Every optional on_action scope is guarded.
- [ ] Every saved scope is guarded at the point of use.
- [ ] No unguarded `capital`, `owner`, `area`, or `active_outbreak` access.
- [ ] No `PREV` chain through an iterator without a saved scope or a test.

## 6. On_action scopes

- [ ] Every subscribed on_action exists on the linked page or in `script_docs`.
- [ ] Every subscribed on_action has the expected scope used by the new trigger and effect.
- [ ] A none/any on_action does not use Country triggers without re-scoping.
- [ ] The subscription uses `on_actions = { ... }`, `events = { ... }`, or `random_events = { ... }`.
- [ ] No base game on_action file is replaced.
- [ ] No variable or scope is expected to carry from an on_action `effect` block into a fired event.
- [ ] No fallback loop can stop time from advancing.

## 7. Event targets

- [ ] Every event target is used from a valid input scope.
- [ ] Every event target that can be null is guarded.
- [ ] Dot chains guard each step that can be null.
- [ ] Parameterized event targets use the correct parameter.
- [ ] No hardcoded location key is used where the request is about a relationship.

## 8. Script values

- [ ] Every tunable number is in a named script value.
- [ ] No base game script value is overridden.
- [ ] No `random_` iterator is used in a script value.
- [ ] The formula order is left to right and top to bottom.
- [ ] The formula does not loop.
- [ ] The value has at most 5 decimal places.
- [ ] The value is calculated in the intended scope.
- [ ] Static modifiers use static values only.

## 9. Localization scopes

- [ ] Every localization key referenced by script exists.
- [ ] Every custom localization `type` matches the scope of its triggers.
- [ ] Every custom localization call uses a matching scope.
- [ ] Every custom localization has a fallback entry.
- [ ] Every modifier name and description key exists.
- [ ] Every event title, description, option, and tooltip key exists.
- [ ] Localization files end with `_l_<language>.yml`.
- [ ] Localization files use UTF-8 with BOM.
- [ ] Script files use UTF-8 with BOM where required.
- [ ] No key is overwritten without the `replace` folder.

## 10. Load order and overwrites

- [ ] New files do not rely on file name order to win a GUI type conflict.
- [ ] Events use first loaded wins and do not use `REPLACE:` or `INJECT:`.
- [ ] Scripted triggers and effects do not use `INJECT:`.
- [ ] `REPLACE:` and `INJECT:` are used only where supported.
- [ ] Direct overwrites are documented in the mod README.
- [ ] Defines are overridden in `loading_screen/common/defines/` and documented.
- [ ] Localization overwrites use the `replace` folder.

## 11. README

- [ ] The mod README lists every file and its purpose.
- [ ] The mod README lists every direct overwrite.
- [ ] The mod README lists every define override with old value, new value, reason, and risk.
- [ ] The mod README lists every base script value override with old value, new value, reason, and risk.
- [ ] The mod README states the target patch.
- [ ] The mod README states what was tested and what was not tested.

## 12. Final checks

- [ ] No unconfirmed API element is present.
- [ ] No em dash or en dash is present in pack text.
- [ ] No placeholder text such as `TODO`, `FIXME`, or `example name - verify` remains unless it is an intentional gap.
- [ ] The report follows the output contract in `SKILL.md`.
- [ ] The report does not claim an in-game test that did not happen.
