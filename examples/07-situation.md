# Example 07: Situation

Patch: EU5 1.4.10 (build 27086590).

This example shows a situation with a monthly spawn chance, visibility, monthly effects, map colors, a tooltip, a legend entry, and an event category. The Situation modding page was last verified for pre-release, so confirm field names against `script_docs` for 1.4.10.

## Situation file

Path: `in_game/common/situations/zz_mymod_situations.txt`

```paradox
zz_mymod_golden_spring = {
    # 5 percent monthly chance once can_start is true.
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

## Event file

The event namespace must be the same as the situation key. The event category `situation` adds the situation icon to the event window.

Path: `in_game/events/zz_mymod_golden_spring_events.txt`

```paradox
namespace = zz_mymod_golden_spring

zz_mymod_golden_spring.1 = {
    type = country_event
    category = situation_event
    title = zz_mymod_golden_spring.1.title
    desc = zz_mymod_golden_spring.1.desc

    option = {
        name = zz_mymod_golden_spring.1.a
        add_prestige = 5
    }
}
```

## GUI file

Path: `in_game/gui/panels/situation/zz_mymod_golden_spring.gui`

```paradox
situation_panel = {
    # SituationView.GetActiveSituation returns the situation for this panel.
    # Add widgets here. Confirm the panel structure in script_docs.
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_golden_spring: "Golden Spring"
 zz_mymod_golden_spring_desc: "A season of growth and opportunity."
 zz_mymod_golden_spring.1.title: "A Golden Opportunity"
 zz_mymod_golden_spring.1.desc: "The season brings new prospects."
 zz_mymod_golden_spring.1.a: "Seize the moment."
 zz_mymod_golden_spring_tooltip: "This location is touched by the Golden Spring."
 zz_mymod_golden_spring_legend: "Touched by the Golden Spring"
```

## Notes

- Situations live in `in_game/common/situations/` and use UTF-8 with BOM.
- `monthly_spawn_chance` accepts a value from 0 to 1. It also accepts a script value.
- `can_start`, `can_end`, `visible`, `on_start`, `on_monthly`, `on_ending`, and `on_ended` are on situation scope.
- `on_monthly` runs on the situation. `every_country` re-scopes to each country. `can_see_situation = root` checks visibility, where `root` is the situation.
- `map_color`, `secondary_map_color`, and `tooltip` are evaluated in Location scope with `scope:target` provided.
- `legend_key` adds an entry to the mapmode legend.
- The GUI file key must match the situation key. The panel uses `situation_panel` and `SituationView.GetActiveSituation`.
- The event category is `situation_event` on the Event modding page. The Situation modding page says `category = situation`. This is a conflict. Verify the exact category value in `script_docs` for 1.4.10. The namespace must match the situation key.
- `activate_situation` and `end_situation` are confirmed effects for forcing start and end.
- The Situation modding page was last verified for pre-release. Confirm all fields against `script_docs` for 1.4.10.

## What to check

- The situation can start after 1400 when France exists.
- The situation is visible to countries that know France.
- The monthly event fires with a low chance.
- The map colors and legend show correctly.
- The situation panel opens without a GUI error.
- No error appears in `error.log`.

Orientation: situations are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,662 effects and 308 event targets that situations use. Confirm situation syntax against script_docs for the target patch.
