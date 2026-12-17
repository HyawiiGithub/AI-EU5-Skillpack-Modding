# Localization

Patch: EU5 1.4.10 (build 27086590).

## File rules

- Localization files live in `in_game/localization/<language>/`.
- The filename must end with `_l_<language>.yml`, for example `zz_mymod_l_english.yml`.
- Files use UTF-8 with BOM. A file without BOM is ignored.
- Files load in reverse alphabetical order. To overwrite a single vanilla key, use `in_game/localization/<language>/replace/`.
- The `replace` folder wins over normal localization files.
- Use a unique key prefix: `zz_mymod_`.

## Format

```yaml
l_english:
 zz_mymod_window_title: "Our Window"
 zz_mymod_button_confirm: "Confirm"
 zz_mymod_button_tooltip: "Confirm the choice."
```

Rules:

- The first line must be the language header, for example `l_english:`.
- Each key is followed by a colon and a quoted string.
- Comments start with `#`.
- Use `$key$` to reuse another localization key.
- Use `[Function]` for data functions.
- Use `#R ... #!` for red text, `#bold` for bold, and `#italic` for italic.
- Use `@gold!` and other icon codes for inline icons.

```yaml
l_english:
 zz_mymod_gold_hint: "Cost: @gold! 25"
 zz_mymod_warning: "#R This choice cannot be undone.#!"
 zz_mymod_reused: "$zz_mymod_window_title$"
```

## Data functions

Data functions are written in square brackets. Functions and promotes chain with dots.

```yaml
l_english:
 zz_mymod_ruler_line: "Our ruler governs from the [ROOT.GetCountry.Custom('zz_mymod_ruler_residence')]."
 zz_mymod_name_line: "[GetName]"
 zz_mymod_variable_line: "[SCOPE.GetLocalVariable('zz_mymod_value').GetValue]"
```

Rules:

- The scope must match the function. `ROOT.GetCountry` returns a Country scope.
- `Custom('name')` calls a custom localization. The custom localization `type` must match the scope.
- Do not use an unconfirmed function. Check the GUI script page or `script_docs`.
- Do not trust a tooltip preview when iterators or `PREV` are involved. R11.

## Scope compatibility

R10: localization keys must match their declared scope.

- A custom localization with `type = country` must use Country-scope triggers.
- A key used in a Character context must be declared for Character scope.
- If a key is used in a different scope, re-scope in the data function or add a matching custom localization.

## Replace folder

To overwrite one vanilla key without replacing the whole file:

```text
in_game/localization/english/replace/zz_mymod_replace_l_english.yml
```

```yaml
l_english:
 vanilla_key_name: "New text for one key."
```

Do not put a full copy of a vanilla localization file in the normal folder. Use the `replace` folder for single keys.

## Example

```yaml
l_english:
 zz_mymod_window_title: "Our Window"
 zz_mymod_window_desc: "A custom window for our mod."
 zz_mymod_button_confirm: "Confirm"
 zz_mymod_button_tooltip: "Confirm the choice."
 zz_mymod_gold_hint: "Cost: @gold! 25"
 zz_mymod_warning: "#R This choice cannot be undone.#!"
 zz_mymod_ruler_line: "Our ruler governs from the [ROOT.GetCountry.Custom('zz_mymod_ruler_residence')]."
```

## Anti-patterns

- Saving the `.yml` file without UTF-8 BOM.
- Using a filename that does not end with `_l_<language>.yml`.
- Using a key that is not defined.
- Using a custom localization from a scope that does not match its `type`.
- Overwriting a vanilla key without the `replace` folder.
- Using an unconfirmed data function.
- Using an em dash or en dash in pack text. Use a hyphen or a colon.

Orientation: v1.4.10 has 484 custom localization keys (https://eu5wiki.org/custom-localization/). Confirm against script_docs for the target patch.
