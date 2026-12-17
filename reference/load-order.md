# Load Order and Overwrites

Patch: EU5 1.4.10 (build 27086590).

## File loading order

- All files load in ASCII order across base game and mods. `00_foo.txt` loads before `01_bar.txt`.
- Files in subfolders load after files in the parent folder. `events/zz_example.txt` loads before `events/example/00_example.txt`.
- The top folders load in this order: `loading_screen`, then `main_menu`, then `in_game`.
- Game objects load in definition order. File order affects visual ordering in screens.

## Direct file overwrite

A mod file with the same path and name as a base game file replaces it completely.

- A mod file wins over a base game or DLC file.
- Among mods, the mod lower in the playlist wins.
- The winning file is used as if the other files did not exist.
- An empty overwrite file still replaces the original.

Use direct overwrite only when no database entry mode exists or when you intentionally replace a whole file. Document the overwrite in the mod README.

## Database entry modes

Most folders under `<top_folder>/common/` support database entry modes.

| Mode | Error if object missing | Behavior |
| --- | --- | --- |
| `INJECT: key` | Yes | Appends the block to the existing object. |
| `REPLACE: key` | Yes | Replaces the existing object. |
| `TRY_INJECT: key` | No | Appends if the object exists, otherwise ignores. |
| `TRY_REPLACE: key` | No | Replaces if the object exists, otherwise ignores. |
| `INJECT_OR_CREATE: key` | No | Appends if the object exists, otherwise creates it. |
| `REPLACE_OR_CREATE: key` | No | Replaces if the object exists, otherwise creates it. |

The keyword must be on a top-level block.

```paradox
INJECT:zz_mymod_example_object = {
    # appended content
}
```

```paradox
REPLACE:zz_mymod_example_object = {
    # full replacement
}
```

Processing order: `INJECT_OR_CREATE -> REPLACE_OR_CREATE -> TRY_INJECT -> TRY_REPLACE -> INJECT -> REPLACE`. Operation type takes priority over filename order. A later `REPLACE:` can overwrite an earlier `INJECT:`.

## Exceptions

### Scripted triggers and effects

`INJECT:` does not work for scripted triggers or scripted effects. It overwrites them as if it were `REPLACE:`. Use a new prefixed macro name instead.

### Events

When multiple events share the same ID, the first loaded event wins. Subfolders load after the parent folder. To modify a base game event, create a new event file that loads before the base game file, for example `0000_zz_mymod_events.txt`, copy the event, and edit it. A `Duplicated event ID` error is expected and harmless.

`REPLACE:` and `INJECT:` do not work for events.

### GUI types and templates

GUI `type` and `template` definitions can be overwritten. The last loaded mod wins, based on playlist position. File names do not decide the winner.

### Defines

Defines use single-value replacement in `loading_screen/common/defines/`. See `reference/defines.md`.

### On actions

On_actions allow appending a new `on_actions` block. The On_actions page says only a new `on_actions` block can be added to an existing on_action. You cannot replace `trigger` or `effect` without replacing the whole file. See `reference/on-actions.md`.

### Localization

Later loaded localization keys do not overwrite earlier keys. To overwrite a single key, put the file in `in_game/localization/<language>/replace/`. The `replace` folder wins over normal localization files.

## Anti-patterns

- Editing base game files directly.
- Relying on file name order to win a GUI type conflict.
- Using `INJECT:` on a scripted trigger or effect.
- Using `REPLACE:` on an event.
- Forgetting that subfolder files load after parent-folder files.
- Using `REPLACE:` when `INJECT:` is enough, which removes fields you did not intend to remove.
- Assuming a lower playlist position wins for events. Events use first loaded wins.

Orientation: load order is not a counted wiki surface. The v1.4.10 pack covers 73 define groups and 256 on_actions that these rules affect. Confirm against script_docs for the target patch.
