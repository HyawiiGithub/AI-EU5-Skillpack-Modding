# Example 08: Disaster

Patch: EU5 1.4.10 (build 27086590).

This example shows a disaster with a monthly spawn chance, a modifier, monthly effects, an end condition, a map mode, and an image. The Disaster modding page was last verified for 1.0, so confirm field names against `script_docs` for 1.4.10.

## Disaster file

Path: `in_game/common/disasters/zz_mymod_disasters.txt`

```paradox
zz_mymod_plague_disaster = {
    # 2 percent monthly chance once can_start is true.
    monthly_spawn_chance = 0.02

    can_start = {
        stability <= 25
        current_year >= 1400
    }

    modifier = {
        monthly_stability = -0.1
    }

    can_end = {
        OR = {
            current_year > 1500
            var:zz_mymod_disaster_progress >= 90
        }
    }

    on_start = {
        set_variable = {
            name = zz_mymod_disaster_progress
            value = 0
        }
    }

    on_monthly = {
        random_list = {
            11 = { }
            1 = {
                trigger_event_non_silently = {
                    id = zz_mymod_plague_disaster.1
                }
            }
        }
    }

    on_end = {
        remove_variable = zz_mymod_disaster_progress
    }

    fire_only_once = yes

    # Replace with a mapmode key confirmed in script_docs.
    map_mode = zz_mymod_mapmode

    # Path to a .dds illustration.
    image = "gfx/interface/illustrations/disaster/zz_mymod_plague.dds"
}
```

## Event file

The event namespace must be the same as the disaster key. The event category `disaster` adds the disaster icon to the event window.

Path: `in_game/events/zz_mymod_plague_disaster_events.txt`

```paradox
namespace = zz_mymod_plague_disaster

zz_mymod_plague_disaster.1 = {
    type = country_event
    category = disaster_event
    title = zz_mymod_plague_disaster.1.title
    desc = zz_mymod_plague_disaster.1.desc

    option = {
        name = zz_mymod_plague_disaster.1.a
        add_stability = -1
        add_prestige = 5
    }
}
```

## GUI file

Path: `in_game/gui/panels/disaster/zz_mymod_plague_disaster.gui`

```paradox
disaster_panel = {
    # DisasterView.GetDisaster returns the disaster for this panel.
    # Add widgets here. Confirm the panel structure in script_docs.
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_plague_disaster: "The Plague"
 zz_mymod_plague_disaster_desc: "A deadly disease spreads through the realm."
 zz_mymod_plague_disaster.1.title: "The Plague Spreads"
 zz_mymod_plague_disaster.1.desc: "Our people are falling ill."
 zz_mymod_plague_disaster.1.a: "We must endure."
```

## Notes

- Disasters live in `in_game/common/disasters/` and use UTF-8 with BOM.
- `monthly_spawn_chance` accepts a value from 0 to 1. It also accepts a script value.
- `can_start`, `on_start`, `on_monthly`, and `on_end` are on Country scope.
- `can_end` is on Country scope with `scope:disaster` provided as the disaster type scope.
- `modifier` applies a country modifier while the disaster is active.
- `fire_only_once = yes` limits the disaster to one firing per country.
- `map_mode` accepts a mapmode key. Replace `zz_mymod_mapmode` with a confirmed key.
- `image` is a path to a `.dds` illustration. If omitted, the game uses `placeholder.dds` from the `DISASTER_ILLUSTRATION_PATH` define.
- The GUI file key must match the disaster key. The panel uses `disaster_panel` and `DisasterView.GetDisaster`.
- The event category is `disaster_event` on the Event modding page. The Disaster modding page says `category = disaster`. This is a conflict. Verify the exact category value in `script_docs` for 1.4.10. The namespace must match the disaster key.
- The Disaster modding page was last verified for 1.0. Confirm all fields against `script_docs` for 1.4.10.

## What to check

- The disaster can start after 1400 when stability is at or below 25.
- The monthly stability modifier applies while the disaster is active.
- The monthly event fires with a low chance.
- The disaster ends after 1500 or when the progress variable reaches 90.
- The disaster panel opens without a GUI error.
- No error appears in `error.log`.

Orientation: disasters are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,662 effects and 73 define groups that disasters use. Confirm disaster syntax against script_docs for the target patch.
