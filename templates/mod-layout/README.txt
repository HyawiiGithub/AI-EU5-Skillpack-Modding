EU5 Mod Layout Template
Patch: EU5 1.4.10 (build 27086590)

Built By Hyawii and Jarvis :D Updated Every EU5 Update
https://github.com/HyawiiGithub/AI-EU5-Skillpack-Modding

Copy this folder as the starting point for a new mod. Rename the folder to
your mod name. Replace every "my_mod" and "zz_mymod" value with your own
unique prefix.

CANONICAL FOLDER SKELETON

MyMod/
  .metadata/
    metadata.json              mandatory, valid JSON
    thumbnail.png              optional, under 1 MB, 512x512 recommended
  in_game/
    common/
      on_actions/              append on_actions, events, random_events
      scripted_triggers/       UTF-8 BOM
      scripted_effects/        UTF-8 BOM
      script_values/           named tuning values
      generic_actions/         actions and AI fields
      static_modifiers/        check the recommended top folder
      auto_modifiers/          scaling modifiers
      customizable_localization/
      modifier_type_definitions/
      scripted_guis/           scripted GUI definitions
      scripted_lists/          filtered iterator lists
      missions/
      situations/
      disasters/
      buildings/
      production_methods/
    events/                    namespace and namespace.integer IDs
    localization/
      english/
        zz_mymod_l_english.yml UTF-8 BOM, filename ends _l_english.yml
        replace/               single-key overwrite folder
    gui/
      zz_mymod_windows.gui
      scripted_widgets/
        zz_mymod_windows.txt   maps gui files to windows
  main_menu/
    common/
      static_modifiers/        recommended top folder for static modifiers
      script_values/           recommended top folder for script values
      modifier_type_definitions/
  loading_screen/
    common/
      defines/                 single-value define overrides
  README.md                    what the mod does, overrides, and test status

LOAD STAGES

The top folders load in this order:
  1. loading_screen
  2. main_menu
  3. in_game

Files load in ASCII order across base game and mods. Files in subfolders load
after files in the parent folder. A mod file with the same path and name as a
base game file replaces it completely. Among mods, the mod lower in the
playlist wins on a direct overwrite.

ENCODING

Script .txt files and localization .yml files use UTF-8 with BOM where the
toolchain requires it. Localization files without UTF-8 BOM are ignored.
Localization filenames must end with _l_<language>.yml.

PREFIX RULES

Pick a unique file prefix range, for example 80_ to 89_.
Pick a unique script key prefix, for example zz_mymod_.
Use the prefix for files, scripted triggers, scripted effects, script values,
saved scopes, event namespaces, localization keys, modifiers, and custom
localization keys.

HARD RULES

R1  Never use an unconfirmed API element. State the gap instead.
R2  Every trigger/effect/on_action declares a compatible scope.
R3  Guard every scope:x that may be absent with exists = scope:x or ?=.
R4  trigger_if only inside trigger blocks; add trigger_else if needed.
R5  Check on_action expected scope before subscribing.
R6  Use event targets for relationships (e.g. capital), not assumptions.
R7  Numeric tuning goes in script values.
R8  Unique file prefix range (e.g. 80_, 90_) per mod.
R9  Always create .metadata/metadata.json.
R10 Localization keys must match their declared scope.
R11 Do not treat PREV tooltips as correctness signals with iterators.
R12 Files load in ASCII order; subfolder files load after parent-folder files.

METADATA NOTE

The minimal metadata.json in this pack uses the fields documented on the
Paradox Wiki: name, id, version, supported_game_version, short_description,
tags, relationships, and game_custom_data. Fields such as game_id and
multiplayer_synchronized appear in some mods but are not documented on the
linked wiki pages. Treat them as unconfirmed and verify against script_docs
for the target patch before adding them.

LICENSE

All Rights Reserved. No copying or redistribution without written permission.
See LICENSE.md in the skill pack repository.
