# Triggers

Patch: EU5 1.4.10 (build 27086590).

## Trigger rules

- A trigger returns true or false. It does not change game state.
- Every trigger has supported scopes. Check the detail page or `script_docs`.
- Inline triggers compare a value: `gold >= 100`, `tag = FRA`, `is_ai = no`.
- Block triggers contain other triggers: `AND`, `OR`, `NOT`, `trigger_if`, iterators.
- Use `AND`, `OR`, and `NOT` for logic. Use `all_false`, `any_false`, `calc_true_if`, or `switch` only when confirmed for the target patch.
- Some triggers accept only `=`. If a comparison operator causes a parse error, negate the trigger with `NOT = { ... }`.
- Do not place effects inside a trigger block.

Confirmed trigger examples for 1.4.10:

```paradox
# Country scope
gold >= 100
prestige >= 50
legitimacy >= 50
stability >= 0
army_size >= 10
is_ai = no
is_subject = no
num_locations >= 5
tag = FRA
country_exists = c:FRA
knows_country = c:FRA
```

```paradox
# none/any scope
current_year >= 1400
exists = scope:target
has_variable = zz_mymod_flag
```

```paradox
# Location scope
is_coastal = yes
has_building = zz_mymod_port
```

## `trigger_if` and `trigger_else`

`trigger_if` evaluates display triggers only when its `limit` is true. It is a trigger construct. Use it only inside trigger blocks.

```paradox
trigger = {
    is_ai = no
    trigger_if = {
        limit = {
            has_heir = yes
        }
        prestige >= 50
    }
    trigger_else = {
        legitimacy >= 50
    }
}
```

`trigger_else_if` is also available:

```paradox
trigger_if = {
    limit = {
        gold >= 500
    }
    prestige >= 75
}
trigger_else_if = {
    limit = {
        gold >= 200
    }
    prestige >= 50
}
trigger_else = {
    prestige >= 25
}
```

Rules:

- `trigger_if` and `trigger_else` belong in trigger blocks: event `trigger`, option `trigger`, `potential`, `allow`, `limit`, scripted trigger bodies, and other trigger fields.
- Do not use `trigger_if` in an effect block. Use `if`, `else_if`, and `else` there.
- Add `trigger_else` when the false branch matters. Without it, a failed `trigger_if` simply contributes nothing.
- Keep the `limit` block small. Move repeated conditions into a scripted trigger.

## Guarded dereference pattern

A saved scope or event target can be null. Guard it before you read it.

```paradox
# Pattern 1: explicit exists check
trigger = {
    exists = scope:target
    scope:target = {
        gold >= 100
    }
}
```

```paradox
# Pattern 2: ?= operator
trigger = {
    scope:target ?= {
        gold >= 100
    }
}
```

```paradox
# Pattern 3: event target guard
trigger = {
    capital ?= {
        is_coastal = yes
    }
}
```

```paradox
# Pattern 4: optional on_action scope
trigger = {
    scope:target ?= {
        is_ai = no
    }
}
```

`scope:target ?= { ... }` is equivalent to:

```paradox
AND = {
    exists = scope:target
    scope:target = {
        ...
    }
}
```

Comparison caveat: `ruler ?= scope:target` checks only the left side. If `scope:target` is missing, an error can be printed. Use a block or an explicit `exists = scope:target` check when both sides may be absent.

## Trigger iterators

Trigger iterators start with `any_` and return true if any returned scope passes.

```paradox
any_country = {
    tag = FRA
    gold >= 100
}
```

Use `count` or `percent` to require a number or ratio. Use `filter` with `count` or `percent` to limit the list.

```paradox
any_owned_location = {
    count >= 3
    filter = {
        is_coastal = yes
    }
    has_building = zz_mymod_port
}
```

When a trigger iterator is negated, it behaves as if `count = all` is set. Setting `count = all` explicitly inverts the behavior back. Test negated iterators carefully.

## Anti-patterns

- Putting an effect inside a trigger block.
- Using `trigger_if` in an effect block.
- Calling `gold` in Location scope.
- Calling `is_coastal` in Country scope.
- Reading `scope:x` without `exists = scope:x` or `?=`.
- Assuming `capital` exists.
- Using `PREV` through an iterator and trusting the tooltip.
- Using an unconfirmed trigger name from memory of another game.
- Using `!=` on a trigger that only accepts `=`.

Orientation: v1.4.10 has 1,968 triggers (https://eu5wiki.org/triggers/). Confirm against script_docs for the target patch.
