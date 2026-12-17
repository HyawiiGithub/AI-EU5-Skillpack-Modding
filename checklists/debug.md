# Debug Checklist

Patch: EU5 1.4.10 (build 27086590).

## How to read the log

1. Reproduce the issue in a throwaway campaign or a new game.
2. Open the game's `error.log`. The path is usually under the user data logs folder for Europa Universalis V. Confirm the path for your install.
3. Read the first error first. Later errors are often caused by the first one.
4. Classify each error by meaning, not by exact wording. Error text can change between patches.
5. Fix one class at a time and reload.

## Error classes

### 1. Unknown API

Symptoms:

- The log names a trigger, effect, scope, on_action, event target, or script value that does not exist.
- The log says a key is unknown or invalid.
- The game ignores a block or fails to parse a line.

Common causes:

- A name copied from another Paradox game.
- A typo in a prefixed name.
- A name from an older patch.
- A field name conflict, such as `name =` vs `modifier =` on a modifier effect.

Fixes:

- Check the name on the linked wiki page or in `script_docs`.
- Confirm the supported scope.
- Confirm the field name for the target patch.
- If the name is unconfirmed, remove it and report the gap.

### 2. Scope mismatch

Symptoms:

- The log says a trigger or effect is not valid in the current scope.
- The log says a scope type is wrong.
- A trigger silently returns false or an effect does nothing.

Common causes:

- A Country trigger in Location scope.
- A Location effect in Country scope.
- A none/any on_action using Country triggers without re-scoping.
- An event target used from an invalid input scope.

Fixes:

- Re-scope with a confirmed scope link or event target.
- Move the trigger or effect to a block with the correct scope.
- Check the expected scope of the on_action.
- Check the input scope of the event target.

### 3. Missing scope

Symptoms:

- The log says a scope is null or does not exist.
- The log names `scope:x` or an event target.
- A tooltip shows an error or a blank value.

Common causes:

- `scope:x` was never saved.
- `scope:x` was saved in a different event chain.
- `capital`, `owner`, `area`, or `active_outbreak` is null.
- An optional on_action scope is not set.
- A saved scope was saved in an on_action `effect` block and read in a fired event.

Fixes:

- Guard with `exists = scope:x` or `?=`.
- Save the scope in the same event chain where it is read.
- Re-check the scope contract on the on_action page.
- Use `trigger_if` with a `limit` when the scope is optional.
- Do not carry scopes across concurrent on_action effects and events.

### 4. Localization mismatch

Symptoms:

- The game shows a raw key such as `zz_mymod_events.1.title`.
- The game shows a missing localization error.
- A custom localization shows the wrong text or no text.

Common causes:

- The key is missing from the `.yml` file.
- The `.yml` file has no UTF-8 BOM.
- The filename does not end with `_l_<language>.yml`.
- The custom localization `type` does not match the trigger scope.
- The custom localization has no fallback.
- The key was overwritten by another file without the `replace` folder.

Fixes:

- Add the missing key.
- Save the `.yml` file as UTF-8 with BOM.
- Rename the file to end with `_l_<language>.yml`.
- Match the custom localization `type` to the trigger scope.
- Add a fallback entry.
- Use `in_game/localization/<language>/replace/` for single-key overwrites.

### 5. Load-order conflict

Symptoms:

- A change has no effect.
- Two mods fight over the same object.
- An event does not fire.
- A GUI type looks wrong.
- A define override is ignored.

Common causes:

- A direct overwrite is lower in the playlist than another mod.
- A file name loads before the file it is meant to override.
- An event with the same ID loads later and loses.
- A GUI type is overwritten by a later mod.
- A define override is in the wrong folder.
- A localization key is defined in two files and the wrong one wins.

Fixes:

- Check ASCII order and subfolder order.
- Check playlist position.
- Use `REPLACE:` or `INJECT:` where supported.
- For events, use a new file that loads before the base game file.
- For GUI types, remember the last loaded mod wins.
- For defines, use `loading_screen/common/defines/`.
- For localization, use the `replace` folder.

### 6. Parse error

Symptoms:

- The log reports a parse error with a file and line.
- The game fails to load a file.
- A block is ignored.

Common causes:

- Missing or extra brace.
- Missing `=`.
- A string without quotes where quotes are required.
- A comment without `#`.
- A non-ASCII character in a script file.
- A UTF-8 BOM missing where required.

Fixes:

- Open the file at the reported line.
- Check brace balance.
- Check quotes and `=`.
- Save as UTF-8 with BOM.
- Remove non-ASCII characters from script files.

### 7. Duplicate ID or name

Symptoms:

- The log reports a duplicated event ID.
- The log reports a duplicated scripted trigger or effect name.
- The log reports a duplicated object key.

Common causes:

- An event ID is used twice.
- An inline scripted trigger or effect has the same name as a global one.
- Two files define the same object key.

Fixes:

- Use a unique prefixed ID or name.
- For a base game event override, a `Duplicated event ID` error is expected and harmless when the new file loads first.
- Rename the inline macro.

### 8. AI does nothing

Symptoms:

- The action never appears for the AI.
- The AI never selects the action.
- The AI selects the action but cannot pay for it.

Common causes:

- `ai_prerequisite` is too strict.
- `ai_tick` is `never`.
- `ai_tick_frequency` is too large.
- `ai_will_do` is 0 or negative.
- The action's `potential` or `allow` blocks the AI.
- The AI cannot afford the cost.

Fixes:

- Relax `ai_prerequisite` to the true hard requirements.
- Set `ai_tick` to `monthly` or `daily`.
- Lower `ai_tick_frequency`.
- Raise `ai_will_do`.
- Check `potential` and `allow` in AI context.
- Test in a throwaway campaign with an AI country.

## Triage table

| Class | First check | First fix |
| --- | --- | --- |
| Unknown API | Name and scope on wiki or `script_docs` | Remove or replace the name |
| Scope mismatch | Supported scope of the trigger or effect | Re-scope |
| Missing scope | Where the scope is saved and read | Guard or save again |
| Localization mismatch | Key, BOM, filename, scope | Add key, fix BOM, fix scope |
| Load-order conflict | ASCII order, subfolder order, playlist | Rename, move, or use `REPLACE:` |
| Parse error | Brace balance and line | Fix syntax |
| Duplicate ID | Event ID or macro name | Rename |
| AI does nothing | `ai_prerequisite`, `ai_tick`, `ai_will_do` | Relax gate or raise weight |

## Rules

- Do not hide an error by deleting the feature without telling the user.
- Do not claim the mod is fixed until the error is gone from a fresh log.
- Keep the first error and the last error from each run for the report.
- If the log path or an error message is not confirmed, say so.
