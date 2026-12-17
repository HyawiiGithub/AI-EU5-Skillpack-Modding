# Effects

Patch: EU5 1.4.10 (build 27086590).

## Effect rules

- An effect changes game state. It does not return true or false.
- Every effect has supported scopes. Check the detail page or `script_docs`.
- Inline effects take a value: `add_gold = 25`, `add_prestige = 10`.
- Block effects take a block: `add_opinion = { ... }`, `set_variable = { ... }`.
- Use `if`, `else_if`, and `else` for conditional effects. They use `limit = { ... }`.
- Use `every_`, `ordered_`, and `random_` iterators for effect loops. Do not use `any_` iterators for effects.
- Do not place effects inside trigger blocks.
- Do not use `trigger_if` in an effect block.

Confirmed effect examples for 1.4.10:

```paradox
# Country or International Organization scope
add_gold = 25
add_prestige = 10
add_legitimacy = 5
add_manpower = 1000
add_stability = 1
add_army_tradition = 5
add_navy_tradition = 5
add_government_power = 10
```

```paradox
# Country scope
# The modifier key must be a defined opinion modifier. Confirm the key in script_docs.
add_opinion = {
    modifier = zz_mymod_grateful
    target = c:FRA
    scale = {
        value = 10
    }
}
```

```paradox
# Location scope
add_location_modifier = {
    name = zz_mymod_port_bonus
    years = 5
    mode = add
}
```

Field-name warning: the 1.4.10 EU5 Wiki detail page shows `name =` for `add_location_modifier` and `add_country_modifier`. The Paradox Wiki shows `modifier =`. This is a conflict. Verify the field name against `script_docs` for the target patch before shipping a modifier effect.

```paradox
# none/any scope
set_variable = {
    name = zz_mymod_has_met
    value = yes
}

save_scope_as = zz_mymod_target

trigger_event_non_silently = {
    id = zz_mymod_events.2
}
```

## `?=` safe dereference

In an effect block, `scope:x ?= { ... }` fires the effects only if `scope:x` exists.

```paradox
scope:target ?= {
    add_gold = 100
}
```

This is equivalent to:

```paradox
if = {
    limit = {
        exists = scope:target
    }
    scope:target = {
        add_gold = 100
    }
}
```

Use it for saved scopes, optional on_action scopes, and event targets.

```paradox
capital ?= {
    add_location_modifier = {
        name = zz_mymod_capital_bonus
        years = 5
    }
}
```

```paradox
scope:zz_mymod_target ?= {
    add_prestige = 10
}
```

## Conditional effects

```paradox
if = {
    limit = {
        gold >= 200
    }
    add_prestige = 10
}
else_if = {
    limit = {
        gold >= 100
    }
    add_prestige = 5
}
else = {
    add_stability = -1
}
```

Rules:

- Every `if` and `else_if` needs a `limit` block.
- `else` has no `limit`.
- Do not use `trigger_if` or `trigger_else` here.
- Keep effects in the scope that supports them. Re-scope with a block or an event target first.

## Effect iterators

```paradox
every_owned_location = {
    limit = {
        is_coastal = yes
    }
    add_location_modifier = {
        name = zz_mymod_port_bonus
        years = 1
    }
}
```

```paradox
random_owned_location = {
    limit = {
        is_coastal = yes
    }
    add_location_modifier = {
        name = zz_mymod_port_bonus
        years = 1
    }
}
```

## Anti-patterns

- Using `trigger_if` in an effect block.
- Putting an effect inside a trigger block.
- Calling `add_gold` in Location scope.
- Calling `add_location_modifier` in Country scope without re-scoping.
- Reading `scope:x` without a guard.
- Assuming `capital` or `active_outbreak` exists.
- Using `any_` as an effect iterator.
- Using `random_` inside a script value.
- Using an unconfirmed field name for `add_country_modifier` or `add_location_modifier` without checking `script_docs`.
- Firing an event with a missing ID or an unconfirmed trigger effect form.

Orientation: v1.4.10 has 1,662 effects (https://eu5wiki.org/effects/). Confirm against script_docs for the target patch.
