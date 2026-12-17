# Event Targets

Patch: EU5 1.4.10 (build 27086590).

## Concept

An event target is a scope link. It takes an input scope and returns an output scope. Some event targets take a parameter, such as a disease key.

Use event targets for relationships instead of assuming the relationship exists. For example, use `capital` to reach a country's capital instead of assuming a location or hardcoding a location key.

## Examples from the linked pages

| Event target | Input scope | Output scope | Notes |
| --- | --- | --- | --- |
| `capital` | Country, Dynasty, Province, Area | Location | A country's capital. |
| `area` | Location, Province, Province definition, Privateer, Exploration Ideas | Area | The area that contains the input. |
| `active_outbreak` | Location, Sub unit | Disease outbreak | Usage: `active_outbreak(<disease>)`. |
| `controller` | Location, Sub unit | Country | The country controlling the location or subunit. |
| `owner` | Location | Country | The owner of the location. |
| `ruler` | Country | Character | The country's ruler. |
| `birth_location` | Character | Location | The character's birth location. |
| `consort` | Country | Character | The country's consort. |
| `country_color` | Country | Color | The country's color. |
| `active_mission` | Country | Mission | The country's active mission. |

Check the detail page for the full input and output scope list. Some targets list more input scopes than the summary table shows.

## Usage

```paradox
# Trigger: is the capital coastal?
capital ?= {
    is_coastal = yes
}

# Trigger: does the capital's owner have 100 gold?
capital.owner ?= {
    gold >= 100
}

# Effect: add a modifier to the capital
capital ?= {
    add_location_modifier = {
        name = zz_mymod_capital_bonus
        years = 5
    }
}
```

```paradox
# Parameterized event target: guard the outbreak
# Replace zz_mymod_plague with a disease key confirmed in script_docs.
active_outbreak(zz_mymod_plague) ?= {
    save_scope_as = zz_mymod_outbreak
}
```

## Guard rule

An event target can return null. Guard it before reading or changing it.

- In triggers: `capital ?= { ... }` or `exists = capital` then `capital = { ... }`.
- In effects: `capital ?= { ... }` or `if = { limit = { exists = capital } capital = { ... } }`.
- For a parameterized target: `active_outbreak(<disease>) ?= { ... }`.
- For a dot chain: guard each step that can be null. `capital.owner ?= { ... }` guards the final owner, but check whether `capital` itself can be null in your context.

Do not write:

```paradox
# Wrong: capital may be null
capital = {
    add_location_modifier = {
        name = zz_mymod_capital_bonus
        years = 5
    }
}
```

## Input scope checks

- `capital` works from Country, Dynasty, Province, and Area. It does not work from Location.
- `area` works from Location, Province, Province definition, Privateer, and Exploration Ideas.
- `owner` works from Location.
- `ruler` works from Country.
- `active_outbreak(<disease>)` works from Location and Sub unit.

If the current scope is wrong, re-scope first.

```paradox
# From Country scope to its capital Location, then to the area
capital ?= {
    area ?= {
        save_scope_as = zz_mymod_capital_area
    }
}
```

## Anti-patterns

- Assuming `capital` exists.
- Assuming `active_outbreak(<disease>)` exists.
- Calling `owner` from Country scope.
- Calling `capital` from Location scope.
- Chaining `a.b.c` without guarding a step that can be null.
- Hardcoding a location key when the request is about "the capital" or "the owner".
- Using a scope link that is not on the event targets page or in `script_docs`.

Orientation: v1.4.10 has 308 event targets (https://eu5wiki.org/event-targets/). Confirm against script_docs for the target patch.
