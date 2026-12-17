# Custom Localization

Patch: EU5 1.4.10 (build 27086590).

## What it is

Custom localization picks a localization key based on triggers. It is defined in `in_game/common/customizable_localization/` and called from a localization string with `Custom('name')`.

The linked 1.4.10 wiki lists 484 custom localization keys. Each key declares a scope and a set of entries.

## Structure

```paradox
zz_mymod_ruler_residence = {
    type = country
    random_valid = no

    text = {
        trigger = {
            has_heir = yes
        }
        localization_key = zz_mymod_royal_palace
    }

    text = {
        trigger = {
            legitimacy >= 50
        }
        localization_key = zz_mymod_presidential_palace
    }

    text = {
        trigger = {
            any_owned_location = {
                is_coastal = yes
            }
        }
        localization_key = zz_mymod_seaside_palace
    }

    text = {
        trigger = {
            always = no
        }
        fallback = yes
        localization_key = zz_mymod_palace
    }
}
```

Fields:

- `type`: the scope used for the triggers. Examples: `country`, `character`, `building`.
- `random_valid`: `yes` picks a random valid entry. `no` or omitted picks the first valid entry.
- `text`: one entry. Contains `trigger`, `localization_key`, and optional `fallback = yes`.
- `fallback = yes`: used when no other entry is valid, even if its trigger is false.

## Scope compatibility rule

R10: localization keys must match their declared scope.

- A custom localization with `type = country` must use Country-scope triggers.
- A custom localization with `type = character` must use Character-scope triggers.
- If a trigger needs another scope, re-scope inside the trigger block with a valid scope link.
- The localization key used in `localization_key` must exist in a `.yml` file.

```paradox
# Valid: Country scope, Country trigger
type = country
text = {
    trigger = {
        is_ai = no
    }
    localization_key = zz_mymod_player_country
}
```

```paradox
# Invalid: Country scope, Location trigger
type = country
text = {
    trigger = {
        is_coastal = yes
    }
    localization_key = zz_mymod_coastal
}
```

## Usage

Call the custom localization with `Custom('name')` in a localization string. The scope must match the declared `type`.

```yaml
l_english:
 zz_mymod_event.1.d: "Our ruler governs from the [ROOT.GetCountry.Custom('zz_mymod_ruler_residence')]."
```

The example from the Paradox Wiki uses `[ROOT.GetCountry.Custom('ruler_residence')]` for a `type = country` custom localization. Confirm the exact data function chain for the target patch.

## Localization file rules

- Localization files use `.yml` format and UTF-8 with BOM. A file without BOM is ignored.
- The filename must end with `_l_<language>.yml`, for example `zz_mymod_l_english.yml`.
- Localization files load in reverse alphabetical order. To overwrite a single vanilla key, use the `replace` folder: `in_game/localization/english/replace/zz_mymod_replace_l_english.yml`.
- Every key referenced by `localization_key` must be defined.

```yaml
l_english:
 zz_mymod_royal_palace: "royal palace"
 zz_mymod_presidential_palace: "presidential palace"
 zz_mymod_seaside_palace: "seaside palace"
 zz_mymod_palace: "palace"
```

## Example from the linked pages

The Paradox Wiki example uses a `ruler_residence` custom localization with `type = country`, entries for monarchy, republic, coastal locations, and a fallback. The example above is a prefixed version of that pattern.

## Anti-patterns

- Using a Location trigger in a `type = country` custom localization.
- Calling `Custom('name')` from a scope that does not match the declared `type`.
- Forgetting the fallback entry.
- Using a `localization_key` that is not defined in a `.yml` file.
- Saving the `.yml` file without UTF-8 BOM.
- Using a filename that does not end with `_l_<language>.yml`.
- Relying on load order to overwrite a single vanilla key instead of using the `replace` folder.

Orientation: v1.4.10 has 484 custom localization keys (https://eu5wiki.org/custom-localization/). Confirm against script_docs for the target patch.
