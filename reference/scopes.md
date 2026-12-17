# Scopes

Patch: EU5 1.4.10 (build 27086590).

## What a scope is

A scope is the game object that the current script block points at. A trigger or effect runs "in scope". A Country-scope trigger such as `gold` only works when the current scope is a Country or an International Organization. A Location-scope trigger such as `is_coastal` only works in Location scope.

Check the supported scopes on the wiki detail page or in `script_docs` before using a trigger or effect.

## Root scope

Every scripted element has a base scope. Use `root` to return to it.

- A country event has Country root.
- A location event has Location root.
- An on_action has the expected scope listed on its page. For example, `monthly_country_pulse` has Country root.
- A scripted effect or scripted trigger runs in the scope of its caller.

Example:

```paradox
# Country event root
root = {
    add_gold = 25
}
```

## Saved scopes and `scope:name`

Save a scope with `save_scope_as` and read it with `scope:name`.

```paradox
# In an event immediate block
capital = {
    save_scope_as = zz_mymod_capital
}
```

```paradox
# Later in the same event chain
scope:zz_mymod_capital ?= {
    add_location_modifier = {
        name = zz_mymod_capital_bonus
        years = 5
    }
}
```

Rules:

- A saved scope can be null. Guard it with `exists = scope:name` or `?=`.
- Saved scopes persist through an unbroken event chain. They do not carry from an on_action `effect` block into an event fired by the same on_action.
- Use a unique prefix for saved scope names to avoid collisions.

## Scope links and dot chains

Use scope links to move to a related object.

```paradox
# From Country scope to its capital Location
capital ?= {
    is_coastal = yes
}

# From Location scope to its owner Country
owner ?= {
    gold >= 100
}

# Dot chain: country capital owner
capital.owner ?= {
    tag = FRA
}
```

Common links confirmed on the linked pages:

| Link | From | To |
| --- | --- | --- |
| `capital` | Country, Dynasty, Province, Area | Location |
| `owner` | Location | Country |
| `area` | Location, Province, Province definition, Privateer, Exploration Ideas | Area |
| `ruler` | Country | Character |
| `birth_location` | Character | Location |
| `controller` | Location, Sub unit | Country |
| `active_outbreak(<disease>)` | Location, Sub unit | Disease outbreak |

## Iterators

Iterators run a block over a list of scopes.

| Prefix | Kind | Behavior |
| --- | --- | --- |
| `any_<name>` | Trigger iterator | True if any returned scope passes the contained triggers. |
| `every_<name>` | Effect iterator | Runs the effects on every returned scope. |
| `ordered_<name>` | Effect iterator | Orders returned scopes with `order_by` and runs on the selected position. |
| `random_<name>` | Effect iterator | Runs the effects on one random returned scope. |

Trigger iterator example:

```paradox
any_country = {
    tag = FRA
    gold >= 100
}
```

Trigger iterators can use `count` or `percent` to require a number or ratio, and `filter` to limit the list when `count` or `percent` is used.

```paradox
any_owned_location = {
    count >= 3
    filter = {
        is_coastal = yes
    }
    has_building = zz_mymod_port
}
```

Effect iterator example:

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

Random effect iterator example:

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

Rules:

- `any_` is a trigger iterator. Do not put effects inside it.
- `every_`, `ordered_`, and `random_` are effect iterators. Do not use them as triggers.
- `random_` is not allowed inside script value formulas.
- `PREV` changes meaning with iterators and stacked links. Do not trust a tooltip preview as proof. Restructure with a saved scope when the scope chain is complex.

## Re-scoping

Use a scope block to change scope for a group of triggers or effects.

```paradox
# Trigger block in Country scope
capital ?= {
    is_coastal = yes
}
```

```paradox
# Effect block in Country scope
capital ?= {
    add_location_modifier = {
        name = zz_mymod_capital_bonus
        years = 5
    }
}
```

If a trigger or effect needs a different scope, move into that scope first. Do not call a Location trigger directly from Country scope.

## Guarding absent scopes

A scope can be absent. Examples: a country has no capital, a location has no active outbreak, an on_action optional scope is not set, or a saved scope was never saved.

Use one of these guards:

```paradox
# Trigger guard
exists = scope:target
scope:target = {
    gold >= 100
}
```

```paradox
# Trigger guard with ?=
scope:target ?= {
    gold >= 100
}
```

```paradox
# Effect guard
scope:target ?= {
    add_gold = 100
}
```

```paradox
# Event target guard
capital ?= {
    is_coastal = yes
}
```

Do not write `scope:target = { ... }` without a guard when `scope:target` may be null.

## Anti-patterns

- Calling a Country trigger in Location scope.
- Calling a Location effect in Country scope without re-scoping.
- Using `scope:x` without `exists = scope:x` or `?=`.
- Assuming `capital` always exists.
- Assuming `active_outbreak(<disease>)` always exists.
- Using `PREV` through an iterator and trusting the tooltip.
- Saving a scope in an on_action `effect` block and reading it in an event fired by the same on_action.
- Using `random_` inside a script value.

Orientation: v1.4.10 has 143 scopes (https://eu5wiki.org/scopes/). Confirm against script_docs for the target patch.
