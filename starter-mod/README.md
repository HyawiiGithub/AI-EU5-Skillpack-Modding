# Starter Mod

Patch: EU5 1.4.10 (build 27086590).

This is a copyable mod skeleton. It shows the minimum folder layout, metadata, script files, localization, and a few prefixed examples.

## Copy steps

1. Copy the `starter-mod/` folder to your mod folder.
2. Rename the folder to your mod name.
3. Replace `my_mod` in `.metadata/metadata.json` with your mod id.
4. Replace `zz_mymod` with your own unique prefix in every file.
5. Replace `zz_mymod_events` with your own event namespace.
6. Update `supported_game_version` if the target patch is not 1.4.
7. Run `checklists/pre-flight.md` before adding new files.
8. Run `checklists/post-write.md` after writing.
9. Load the mod in a throwaway campaign and read `error.log`.

## File list

| Path | Purpose |
| --- | --- |
| `.metadata/metadata.json` | Mod metadata. Mandatory. |
| `in_game/common/on_actions/zz_mymod_on_actions.txt` | Subscribes to `monthly_country_pulse` and runs a prefixed on_action. |
| `in_game/common/scripted_triggers/zz_mymod_triggers.txt` | Prefixed scripted trigger. |
| `in_game/common/scripted_effects/zz_mymod_effects.txt` | Prefixed scripted effect. |
| `in_game/common/script_values/zz_mymod_values.txt` | Named tuning values. |
| `in_game/common/generic_actions/zz_mymod_actions.txt` | Generic action with AI fields. |
| `in_game/common/customizable_localization/zz_mymod_custom_loc.txt` | Country custom localization with fallback. |
| `in_game/events/zz_mymod_events.txt` | Country event. |
| `in_game/localization/english/zz_mymod_l_english.yml` | Localization keys. |
| `main_menu/common/static_modifiers/zz_mymod_static_modifiers.txt` | Static modifier sample. |

## Encoding

- Script `.txt` files use UTF-8 with BOM.
- Localization `.yml` files use UTF-8 with BOM.
- The localization filename ends with `_l_english.yml`.
- `.metadata/metadata.json` is plain UTF-8 JSON.

## Prefix rules

- File prefix range: `80_` to `89_` for files that need a numeric prefix.
- Script key prefix: `zz_mymod_`.
- Event namespace: `zz_mymod_events`.
- Saved scope prefix: `zz_mymod_`.
- Localization key prefix: `zz_mymod_`.

## What the starter mod does

- The monthly on_action adds 1 prestige when the country has at least 200 gold.
- The event fires for a player country with at least 200 gold after 1400 and grants a reward.
- The generic action spends 50 gold to add 5 army tradition. The AI can use it.
- The static modifier is a sample. It is not applied by any file in this starter.
- The custom localization picks a palace name based on `has_heir` and a fallback.

## Test status

This starter mod is a skeleton. It has not been loaded in game by the pack author. Load it in a throwaway campaign and read `error.log` before shipping.

## Metadata note

The metadata template uses the fields documented on the Paradox Wiki: `name`, `id`, `version`, `supported_game_version`, `short_description`, `tags`, `relationships`, and `game_custom_data`. Fields such as `game_id` and `multiplayer_synchronized` appear in some mods but are not documented on the linked wiki pages. Treat them as unconfirmed and verify against `script_docs` for the target patch before adding them.

## License

All Rights Reserved. See `LICENSE.md` in the skill pack repository. No copying or redistribution without written permission.
