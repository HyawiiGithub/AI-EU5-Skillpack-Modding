# Example 04: Script Values

Patch: EU5 1.4.10 (build 27086590).

This example shows named values, a formula, a conditional, an iterator, `@` values, and an AI weight.

## Values file

Path: `main_menu/common/script_values/zz_mymod_values.txt`

```paradox
# File-local constants. They cannot read game state.
@zz_mymod_base_cost = 100
@zz_mymod_cost_multiplier = 1.5

# Simple named values.
zz_mymod_treasury_threshold = 200
zz_mymod_treasury_prestige = 10

# Formula. Operators evaluate left to right, top to bottom.
zz_mymod_build_cost = {
    value = @zz_mymod_base_cost
    multiply = @zz_mymod_cost_multiplier
    add = 25
}

# Conditional value.
zz_mymod_reward = {
    if = {
        limit = {
            prestige >= 67
        }
        value = 75
    }
    else_if = {
        limit = {
            prestige >= 33
        }
        value = 50
    }
    else = {
        value = 25
    }
}

# Iterator value. random_ is not allowed in script values.
zz_mymod_owned_location_ratio = {
    value = 0
    every_owned_location = {
        add = 1
    }
    divide = num_locations
}

# AI weight with a description key.
zz_mymod_ai_weight = {
    value = 10
    if = {
        limit = {
            gold >= 500
        }
        add = {
            desc = zz_mymod_ai_weight_rich
            value = 20
        }
    }
}
```

## Usage in an event

```paradox
zz_mymod_events.30 = {
    type = country_event
    title = zz_mymod_events.30.title
    desc = zz_mymod_events.30.desc

    trigger = {
        gold >= zz_mymod_treasury_threshold
    }

    option = {
        name = zz_mymod_events.30.a
        add_gold = zz_mymod_reward
        add_prestige = zz_mymod_treasury_prestige
    }
}
```

## Usage in an action AI block

```paradox
ai_will_do = {
    value = zz_mymod_ai_weight
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_events.30.title: "A Reward"
 zz_mymod_events.30.desc: "Our service has earned a reward."
 zz_mymod_events.30.a: "Accept the reward."
 zz_mymod_ai_weight_rich: "The treasury is full."
```

## Notes

- Named values live in `common/script_values`. The Paradox Wiki recommends `main_menu` as the top folder. Confirm the load stage for the target patch.
- Do not override a base game script value. Use a prefixed name.
- Operators evaluate left to right, top to bottom. There is no order of operations.
- Script values support at most 5 decimal places.
- A script value is calculated in the scope where it is called. Use a scope link when the formula must read a specific object.
- `every_` and `ordered_` iterators are allowed. `random_` is not allowed.
- The iterator example divides by `num_locations`. Make sure the country has at least one location before the value is used.
- `@` values are file-local constants. They cannot read game state.
- `desc = loc_key` adds a description to the tooltip.
- To show a script value in localization, confirm the exact function form in `script_docs`. The pack mentions `Scope.ScriptValue('name')` and `ShowNamedValue('name')` as candidates.

## What to check

- The event fires when gold is at least 200.
- The reward is 25, 50, or 75 depending on prestige.
- The AI weight is 10, or 30 when gold is at least 500.
- No base game script value is overridden.
- No error appears in `error.log`.

Orientation: v1.4.10 has 1,296 script values (https://eu5wiki.org/script-values/). Confirm against script_docs for the target patch.
