# Versioning

Patch: EU5 1.4.10 (build 27086590).

## Pack version

Use the form `<game patch>-r<pack revision>`.

- `1.4.10-r1` is the first pack revision for game patch 1.4.10.
- `1.4.10-r2` is the second pack revision for game patch 1.4.10.
- `1.5.0-r1` is the first pack revision for game patch 1.5.0.

Rules:

- The game patch part matches the game version the pack documents.
- The revision part increases when the pack changes without a game patch change.
- The revision part resets to 1 when the game patch changes.
- The build number is recorded in the baseline and changelog, not in the branch name.

## Branch versioning

- Branch names are stable: `main`, `examples`, `ui`, `balance`, `gameplay`, `starter`, `patches`.
- Every topic branch is cut from `main` and contains the core pack plus its own folder.
- When `main` changes, rebase or merge the topic branches so they carry the same core pack.
- Do not rename a branch for a patch update. Update the files on the branch.

## Game version in metadata

The starter mod uses `"supported_game_version": "1.4.*"` in `.metadata/metadata.json`.

- Use `1.4.*` for a mod that supports the 1.4 patch line.
- Use a narrower value if the mod depends on a specific patch.
- Update the value when the mod is tested on a new patch.

## Compatibility

- A pack revision for an old game patch is not a compatibility promise for a new patch.
- A mod built with this pack is not automatically compatible with a new game patch.
- Always check `script_docs` for the target patch.
- Always test the mod in a throwaway campaign after a game update.

## Changelog

Every pack revision needs a changelog entry. Use `updates/changelog-template.md`.

## Orientation

This versioning scheme starts from the v1.4.10 baseline: 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions (177 fired from code), 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
