# On Actions Deep Dive

Patch: EU5 1.4.10 (build 27086590).

## Expected scope

Every on_action declares an expected scope. The expected scope is the root scope of the on_action's `trigger`, `effect`, and fired events unless the on_action page lists extra scopes.

Check the expected scope before subscribing. A Country on_action gives Country root. A none/any on_action does not promise Country root.

The linked views for 1.4.10 expose four expected-scope groups:

| Expected scope | Count | Examples |
| --- | ---: | --- |
| `none/any` | 174 | `on_character_death`, `on_character_birth`, `on_annex`, `on_building_built`, `on_colonize_annex` |
| `Country` | 77 | `monthly_country_pulse`, `biyearly_country_pulse`, `yearly_country_pulse`, `four_yearly_country_pulse`, `on_election`, `on_exploration_success` |
| `Location` | 3 | `earthquake_location_pulse`, `volcano_location_pulse`, `on_location_changed_owner` |
| `Exploration` | 1 | `on_exploration_monthly_pulse` |

The wiki lists 256 on_actions. Its data feed includes one documentation row, so the scope counts cover 255 playable entries. Code-fired count is 177. The number 174 is the `none/any` scope count, not the code-fired count.

## Selected on_actions

| On action | Expected scope | Fired from code |
| --- | --- | --- |
| `monthly_country_pulse` | Country | Yes |
| `biyearly_country_pulse` | Country | Yes |
| `yearly_country_pulse` | Country | Yes |
| `four_yearly_country_pulse` | Country | Yes |
| `on_election` | Country | Yes |
| `on_exploration_success` | Country | Yes |
| `on_exploration_monthly_pulse` | Exploration | Yes |
| `earthquake_location_pulse` | Location | Yes |
| `volcano_location_pulse` | Location | Yes |
| `on_location_changed_owner` | Location | Yes |
| `on_character_death` | none/any | Yes |
| `on_character_birth` | none/any | Yes |
| `on_annex` | none/any | Yes |
| `on_building_built` | none/any | Yes |
| `on_colonize_annex` | none/any | Yes |

Always confirm the exact expected scope and extra scopes on the on_action detail page for the target patch.

## Subscription pattern

Do not replace a base game on_action file. Append a new on_action with `on_actions = { ... }`.

```paradox
# in_game/common/on_actions/zz_mymod_on_actions.txt
monthly_country_pulse = {
    on_actions = {
        zz_mymod_monthly_country_pulse
    }
}

zz_mymod_monthly_country_pulse = {
    trigger = {
        is_ai = no
        current_year >= 1400
    }
    effect = {
        if = {
            limit = {
                gold >= 100
            }
            add_prestige = 1
        }
    }
}
```

Rules:

- Use a unique prefix for the new on_action name.
- The On_actions page says only a new `on_actions` block can be added to an existing on_action. Do not append `events` or `random_events` to a vanilla on_action unless `script_docs` confirms it for the target patch.
- You cannot replace `trigger` or `effect` without replacing the whole file.
- The `effect` block and fired events run concurrently. Scopes or local variables set in the `effect` block do not carry into an event fired by the same on_action.
- Delays are supported. An event with a delay must be valid when the on_action runs and when the delay ends.
- Avoid fallback loops. A fallback loop can stop time from advancing.

## On_action blocks

An on_action can contain:

- `trigger`: conditions for firing.
- `effect`: effects run in the on_action scope.
- `events`: events that always fire if their trigger is true.
- `random_events`: one event chosen by weight.
- `first_valid`: first event whose trigger is true.
- `on_actions`: other on_actions to call.
- `random_on_action`: one on_action chosen by weight.
- `first_valid_on_action`: first valid on_action.
- `fallback`: on_action called if nothing else fires.
- `weight_multiplier`: weight adjustment for random lists.

Use `delay = { days = N }`, `delay = { months = N }`, or `delay = { years = N }` to delay later entries.

## Guard pattern

The examples use `scope:target` as a placeholder for the optional scope listed on the on_action detail page. Confirm the exact scope name in `script_docs` before use. Guard optional scopes from the on_action.

```paradox
# The Paradox Wiki lists on_exploration_success as root = country,
# scope:target = area, scope:actor = character. Confirm in script_docs.
zz_mymod_on_exploration_success = {
    trigger = {
        exists = scope:target
    }
    effect = {
        scope:target ?= {
            save_scope_as = zz_mymod_explored_area
        }
        scope:actor ?= {
            save_scope_as = zz_mymod_explorer
        }
    }
}
```

```paradox
# none/any on_action: do not assume Country root
zz_mymod_on_character_death = {
    trigger = {
        exists = scope:target
    }
    effect = {
        scope:target ?= {
            save_scope_as = zz_mymod_dead_character
        }
    }
}
```

Rules:

- Check the expected scope before using Country triggers.
- Guard every optional scope with `exists = scope:x` or `?=`.
- Do not assume a scope from the on_action page is present. The page lists the scope contract; optional scopes can still be null.
- For a none/any on_action, re-scope to a country or character before calling scoped triggers or effects.

## `on_game_start`

`on_game_start` runs before country selection. If the on_action needs `is_ai`, delay the call by one day so the country is selected first. The On_actions page gives this exact pattern:

```paradox
on_game_start = {
    on_actions = {
        delay = { days = 1 }
        zz_mymod_game_start
    }
}

zz_mymod_game_start = {
    effect = {
        if = {
            limit = {
                is_ai = yes
            }
            add_prestige = 1
        }
    }
}
```

Confirm the `on_game_start` scope in `script_docs` for the target patch.

## Calling an on_action from an effect

The On_actions page shows that an on_action can be called with `trigger_event_non_silently = { on_action = on_action_name }` and the silent form. An optional `days`, `months`, or `years` field delays the call. Confirm the exact form in `script_docs`.

## Random events fields

`random_events` supports `chance_to_happen`, `chance_of_no_event`, and `sample_count` on the linked page. Use `chance_of_no_event` to keep rare events rare. Use `sample_count` to limit how many events are evaluated for performance.

## Scope conflicts

The 1.4.10 EU5 Wiki expected-scope groups and the Paradox Wiki scope lists can differ. For example, the 1.4.10 wiki lists `on_character_death` as none/any, while the Paradox Wiki lists root = country and `scope:target` = character. The 1.4.10 wiki lists `on_annex` as none/any, while the Paradox Wiki lists root = country doing the annexing and `scope:target` = country being annexed. Check the detail page and `script_docs` for the target patch before assuming a root scope.

## Parallelisation note

The events block called by an on_action is parallelised. On_action effects can run in parallel. Do not rely on one on_action effect finishing before another starts. Use variables and guards when two on_actions touch the same state. For performance, an event that applies effects to many scopes can be better than a large on_action effect block.

## Anti-patterns

- Subscribing to a Country on_action and using Country triggers in a none/any root without re-scoping.
- Replacing a base game on_action file to change one trigger.
- Reading a variable set in an on_action `effect` block from an event fired by the same on_action.
- Forgetting a guard on `scope:target` or another optional scope.
- Using an on_action name that is not on the linked page or in `script_docs`.
- Assuming "fired from code = No" means the on_action never runs. It can be called by script or by another on_action.
- Using `is_ai` in `on_game_start` without a delay.

Orientation: v1.4.10 has 256 on_actions, 177 fired from code (https://eu5wiki.org/on-actions/). Confirm against script_docs for the target patch.
