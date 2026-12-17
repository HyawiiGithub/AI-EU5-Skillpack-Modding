# Situations

Patch: EU5 1.4.10 (build 27086590).

The Situation modding page was last verified for pre-release. Confirm field names against `script_docs` for 1.4.10.

## File location

Situations live in `in_game/common/situations/` and use UTF-8 with BOM. Icons go in `gfx/interface/icons/situations`.

## Structure

```paradox
zz_mymod_golden_spring = {
    monthly_spawn_chance = 0.05

    can_start = {
        current_year >= 1400
        country_exists = c:FRA
    }

    can_end = {
        OR = {
            current_year > 1500
            NOT = {
                country_exists = c:FRA
            }
        }
    }

    visible = {
        knows_country = c:FRA
    }

    on_start = {
        set_variable = {
            name = zz_mymod_golden_spring_started
            value = yes
        }
    }

    on_monthly = {
        every_country = {
            limit = {
                can_see_situation = root
            }
            random_list = {
                11 = { }
                1 = {
                    trigger_event_non_silently = {
                        id = zz_mymod_golden_spring.1
                    }
                }
            }
        }
    }

    on_ending = {
        # Runs while the situation is still active.
    }

    on_ended = {
        remove_variable = zz_mymod_golden_spring_started
    }

    map_color = {
        value = map_FRA
    }

    secondary_map_color = {
        value = rgb { 255 0 0 }
    }

    tooltip = {
        custom_tooltip = zz_mymod_golden_spring_tooltip
    }

    legend_key = {
        color = map_FRA
        require_color_on_map = yes
        desc = zz_mymod_golden_spring_legend
    }
}
```

## Starting and ending

- A situation starts when `can_start` is true and the monthly roll succeeds. `monthly_spawn_chance` accepts a value from 0 to 1 and can be a script value.
- `activate_situation` and `end_situation` are confirmed effects for forcing start and end.
- `can_end` ends the situation. `on_ending` runs while the situation is still active. `on_ended` runs after it ends.
- `can_start`, `on_start`, `on_monthly`, `on_ending`, and `on_ended` are on situation scope.
- Situations can hold variables and are a valid scope. Use the `situation` scope link to reach a situation before it is active.

## Visibility

`visible` is a trigger field that determines which countries can see the situation. A country that fulfills the conditions gets the alert and can interact with the situation.

```paradox
visible = {
    knows_country = c:FRA
}
```

## Monthly effects

`on_monthly` runs on the situation. Use `every_country` or another iterator to reach countries, and `can_see_situation = root` to check visibility.

```paradox
on_monthly = {
    every_country = {
        limit = {
            can_see_situation = root
        }
        random_list = {
            11 = { }
            1 = {
                trigger_event_non_silently = {
                    id = zz_mymod_golden_spring.1
                }
            }
        }
    }
}
```

## Map mode

- `map_color`, `secondary_map_color`, and `tooltip` are evaluated in Location scope with `scope:target` provided.
- `map_color` and `secondary_map_color` use scripted color syntax.
- `legend_key` adds an entry to the mapmode legend.
- `is_data_map = yes` uses the `situation_data` mapmode as the base.

## GUI

Create `in_game/gui/panels/situation/<key>.gui` with a `situation_panel` widget. `SituationView.GetActiveSituation` returns the situation for the panel.

```paradox
situation_panel = {
    # Add widgets here. Confirm the panel structure in script_docs.
}
```

## Events

Use `category = situation_event` on the event. The namespace must be the same as the situation key. The Situation modding page says `category = situation`. This is a conflict. Verify the exact category value in `script_docs` for 1.4.10.

## Hints

A `scriptable_hint` can be assigned with `hint_tag`. It appears in the alert and opens with shift-click.

## Additional parameters

- `international_organization_type`: an IO key. The IO must be unique.
- `resolution`: a resolution key.
- `voters`: the key of a global variable list for voting countries.

## Anti-patterns

- Using a situation key without a unique prefix.
- Forgetting `on_ended` cleanup for variables.
- Using `trigger_if` in `on_monthly` or `on_start`.
- Using a Location trigger in situation scope without re-scoping.
- Forgetting the GUI file or using a mismatched key.
- Using an event namespace that does not match the situation key.
- Using an unconfirmed field from a page last verified for pre-release.

Orientation: situations are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,662 effects and 308 event targets that situations use. Confirm situation syntax against script_docs for the target patch.
