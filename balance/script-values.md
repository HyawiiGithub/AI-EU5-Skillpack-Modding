# Script Values for Balance

Patch: EU5 1.4.10 (build 27086590).

## Centralized tuning

Script values are named numbers or formulas. Use them for every tunable number: costs, rewards, thresholds, AI weights, durations, and scaling factors.

- Put named values in `main_menu/common/script_values/` (recommended top folder on the Paradox Wiki) or `in_game/common/script_values/` where the type requires it. Confirm the load stage for the target patch.
- Use a unique prefix: `zz_mymod_`.
- Do not scatter magic numbers through events, effects, triggers, and actions.
- Inline values are allowed, but a named value is easier to tune and audit.

## Do not override base values

Do not replace or shadow a base game script value. Create a new prefixed value and use it in your own script.

- Bad: `REPLACE:army_tradition_mild_bonus = { value = 10 }`.
- Good: `zz_mymod_army_tradition_mild_bonus = { value = 10 }`.

If a request truly requires changing a base value, document it in the mod README:

```text
Vanilla script value: <name>
Vanilla value: <value>
New value: <value>
Reason: <why a new value cannot be used>
Compatibility risk: <other mods that read the same value>
Tested: <what was checked>
```

## Syntax

```paradox
zz_mymod_treasury_threshold = 200

zz_mymod_treasury_reward = {
    value = 25
    multiply = 2
}
```

Operators:

| Operator | Effect |
| --- | --- |
| `value` | Sets the value, overwriting previous operations. |
| `add` | Adds. |
| `subtract` | Subtracts. |
| `multiply` | Multiplies. |
| `divide` | Divides. |
| `modulo` | Remainder after division. |
| `max` | Keeps the larger value. |
| `min` | Keeps the smaller value. |
| `round` | Rounds to an integer. |
| `ceiling` | Rounds up. |
| `floor` | Rounds down. |
| `round_to` | Rounds to the nearest multiple. |
| `fixed_range` | Random fixed-point value in a range. |
| `integer_range` | Random integer in a range. |
| `pow` | Raises to a power. |
| `abs` | Absolute value. |

Operators evaluate left to right, top to bottom. There is no order of operations. Use separate values when order matters.

```paradox
zz_mymod_example_value = {
    add = 5
    multiply = 4
    max = 10
    subtract = 3
    value = 13
}
```

Script values support at most 5 decimal places. The largest positive value is 92233720368547.75807 and the smallest negative value is -92233720368547.75808. Do not create a value loop.

## Conditionals

```paradox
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
```

## Scope

A script value is calculated in the scope where it is called. Use scope links when the formula must read a specific object.

```paradox
zz_mymod_half_treasury = {
    value = gold
    divide = 2
}
```

```paradox
# Calculated in POL scope.
c:POL = {
    add_gold = zz_mymod_half_treasury
}

# Calculated in POL scope regardless of caller.
c:FRA = {
    add_gold = c:POL.zz_mymod_half_treasury
}
```

## Iterators

`every_` and `ordered_` iterators can be used in script values. `random_` is not allowed.

```paradox
zz_mymod_owned_location_count_value = {
    value = 0
    every_owned_location = {
        add = 1
    }
}
```

Put operators inside or outside the iterator block on purpose. To scale a total, divide outside the iterator with a confirmed value or a constant.

```paradox
zz_mymod_owned_location_scaled = {
    value = 0
    every_owned_location = {
        add = 1
    }
    divide = 10
}
```

## @ values

`@` values are file-local constants. They are useful for repeated numbers in one file.

```paradox
@zz_mymod_base_cost = 100
@zz_mymod_cost_multiplier = 1.5

zz_mymod_build_cost = {
    value = @zz_mymod_base_cost
    multiply = @zz_mymod_cost_multiplier
}
```

`@` values cannot read game state. They are replaced in place.

## Localization and descriptions

Use `desc = loc_key` on an operator block to show a description in tooltips.

```paradox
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

Script values can be shown in localization with `Scope.ScriptValue('zz_mymod_ai_weight')` or `ShowNamedValue('zz_mymod_ai_weight')`. Confirm the exact function form for the target patch.

## Examples from the linked pages

Vanilla script values on the 1.4.10 wiki include:

- `army_tradition_mild_bonus` = 5
- `army_tradition_severe_bonus` = 7.5
- `army_tradition_extreme_bonus` = 10
- `army_tradition_mild_penalty` = -5
- `army_tradition_severe_penalty` = -7.5
- `army_tradition_extreme_penalty` = -10
- `build_price_age_of_tradition` = 50
- `build_price_age_of_renaissance` = 100
- `build_price_age_of_reformation` = 400
- `build_price_age_of_revolution` = 1,200
- `burghers_default_satisfaction` = 0.2
- `castle_employment` = 0.5
- `bank_office_build_time` = 365

Use these as reference values when designing a new value. Do not overwrite them.

## Balance patterns

### Cost that scales by age

```paradox
zz_mymod_build_cost = {
    value = 50
    if = {
        limit = {
            current_year >= 1500
        }
        value = 100
    }
    if = {
        limit = {
            current_year >= 1600
        }
        value = 200
    }
}
```

### Reward that scales with a country value

```paradox
zz_mymod_prestige_reward = {
    value = 5
    add = {
        value = prestige
        divide = 10
    }
    max = 25
}
```

### AI weight that rises when rich

```paradox
zz_mymod_ai_weight = {
    value = 10
    if = {
        limit = {
            gold >= 500
        }
        add = 20
    }
    if = {
        limit = {
            current_year >= 1500
        }
        multiply = 1.5
    }
}
```

### Negative cost

```paradox
zz_mymod_cost = 50

zz_mymod_cost_negative = {
    value = 0
    subtract = zz_mymod_cost
}
```

Use the negative value in `add_gold` so the sign is explicit.

## Anti-patterns

- Overriding a base game script value.
- Using `random_` inside a script value.
- Depending on a value on itself.
- Using more than 5 decimal places.
- Putting a tunable number directly in an event or effect.
- Forgetting that the value is calculated in the caller scope.
- Dividing inside an iterator when the intent is to average the total.
- Using a dynamic formula in a static modifier value. Static modifiers accept static script values only.
- Using a script value with a name that collides with a vanilla value.

Orientation: v1.4.10 has 1,296 script values (https://eu5wiki.org/script-values/). Confirm against script_docs for the target patch.
