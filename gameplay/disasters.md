# Disasters

Patch: EU5 1.4.10 (build 27086590).

The Disaster modding page was last verified for 1.0. Confirm field names against `script_docs` for 1.4.10.

## File location

Disasters live in `in_game/common/disasters/` and use UTF-8 with BOM. Icons go in `gfx/interface/icons/disasters`.

## Structure

```paradox
zz_mymod_plague_disaster = {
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

## Starting and ending

- A disaster starts when `can_start` is true and the monthly roll succeeds. `monthly_spawn_chance` accepts a value from 0 to 1 and can be a script value.
- `can_start`, `on_start`, `on_monthly`, and `on_end` are on Country scope.
- `can_end` is on Country scope with `scope:disaster` provided as the disaster type scope.
- `fire_only_once = yes` limits the disaster to one firing per country.
- Once a disaster has naturally ended, it may not refire without a script effect or a console command.

## Modifier

`modifier` applies a country modifier while the disaster is active.

```paradox
modifier = {
    monthly_stability = -0.1
}
```

## Monthly effects

`on_monthly` runs on Country scope. Use it to update variables and fire events.

```paradox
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
```

## Map mode and image

- Disasters do not have unique mapmodes. `map_mode` forces the disaster panel to bring up an existing mapmode.
- `image` is a path to a `.dds` illustration.
- If no image is assigned, the game uses `placeholder.dds` from the `DISASTER_ILLUSTRATION_PATH` define.
- `GetDisasterIllustration( Arg0 )` fetches the illustration in GUI.

## GUI

Create `in_game/gui/panels/disaster/<key>.gui` with a `disaster_panel` widget. `DisasterView.GetDisaster` returns the disaster for the panel.

```paradox
disaster_panel = {
    # Add widgets here. Confirm the panel structure in script_docs.
}
```

## Events

Use `category = disaster_event` on the event. The namespace must be the same as the disaster key. The Disaster modding page says `category = disaster`. This is a conflict. Verify the exact category value in `script_docs` for 1.4.10.

## Hints

A `scriptable_hint` can be assigned with `hint_tag`. It appears in the alert and opens with shift-click.

## Anti-patterns

- Using a disaster key without a unique prefix.
- Forgetting `on_end` cleanup for variables.
- Using `trigger_if` in `on_monthly` or `on_start`.
- Using a Location trigger in Country scope without re-scoping.
- Forgetting the GUI file or using a mismatched key.
- Using an event namespace that does not match the disaster key.
- Using an unconfirmed field from a page last verified for 1.0.
- Forgetting `fire_only_once = yes` when the disaster should not repeat.

Orientation: disasters are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,662 effects and 73 define groups that disasters use. Confirm disaster syntax against script_docs for the target patch.
