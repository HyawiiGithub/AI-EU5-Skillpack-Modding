# Events

Patch: EU5 1.4.10 (build 27086590).

## File location

Event files live in `in_game/events/` or a subfolder. Event files use UTF-8 with BOM.

## Namespace and ID

Every event needs a namespace and an ID in the form `namespace.integer`, where the integer is greater than 0 and less than 10000.

```paradox
namespace = zz_mymod_events

zz_mymod_events.1 = {
    type = country_event
    title = zz_mymod_events.1.title
    desc = zz_mymod_events.1.desc
}
```

## Event types

| Type | Scope |
| --- | --- |
| `country_event` | Country |
| `location_event` | Location |
| `exploration_event` | Exploration |
| `unit_event` | Unit |
| `age_event` | unconfirmed - verify against script_docs |
| `omens_event` | unconfirmed - verify against script_docs |

The linked page lists these types. Confirm the scope of `age_event` and `omens_event` in `script_docs`. If `type` is omitted, the default is likely `country_event`; state the type explicitly and do not rely on the default.

## Basic structure

```paradox
zz_mymod_events.1 = {
    type = country_event
    title = zz_mymod_events.1.title
    desc = zz_mymod_events.1.desc
    historical_info = zz_mymod_events.1.historical_info

    trigger = {
        is_ai = no
        gold >= 100
        current_year >= 1400
    }

    immediate = {
        capital = {
            save_scope_as = zz_mymod_capital
        }
    }

    option = {
        name = zz_mymod_events.1.a
        add_gold = -25
        add_prestige = 10
    }

    option = {
        name = zz_mymod_events.1.b
        add_stability = 1
    }

    after = {
        # cleanup effects
    }
}
```

Fields:

- `title`, `desc`, `historical_info`: localization keys. Non-hidden events need a localized title and description.
- `trigger`: conditions for the event to fire.
- `immediate`: effects run before the event is shown. Saved scopes here can be used in event localization.
- `option`: one choice. Contains `name`, optional `trigger`, optional `historical_option`, optional `ai_will_select` or `ai_weight`, and effects.
- `after`: effects run after an option is selected.
- `fire_only_once = yes`: fires once per campaign globally.
- `orphan = yes`: prevents errors for events not fired from a known source.
- `hidden = yes`: hides the event. The option is picked by AI weight.
- `interface_lock = no`: prevents the event from pausing the game.
- `outcome = positive|negative|neutral`: sound cue.
- `category = situation_event|io_event|disaster_event`: extra graphics and icon. The Situation and Disaster pages show `category = situation` and `category = disaster`. This is a conflict. Verify the exact category value in `script_docs` for the target patch.

## Options and AI

```paradox
option = {
    name = zz_mymod_events.1.a
    historical_option = yes
    ai_will_select = {
        value = 100
    }
    add_gold = 25
}

option = {
    name = zz_mymod_events.1.b
    ai_will_select = {
        value = 30
    }
    add_prestige = 10
}
```

- `ai_will_select` uses a script value.
- `ai_weight` uses mean-time-to-happen style syntax.
- If both are present, `ai_will_select` is used.
- `historical_option = yes` makes the AI pick the option when Historical AI is enabled.

## Dynamic historical events

```paradox
zz_mymod_events.2 = {
    type = country_event
    title = zz_mymod_events.2.title
    desc = zz_mymod_events.2.desc
    fire_only_once = yes

    dynamic_historical_event = {
        tag = POL
        tag = PLC
        from = 1444.1.1
        to = 1500.1.1
        monthly_chance = 10
    }

    option = {
        name = zz_mymod_events.2.a
        add_prestige = 10
    }
}
```

`dynamic_historical_event` requires `fire_only_once = yes` or the game prints an error.

## Firing events

- From an on_action with `events = { ... }` or `random_events = { ... }`.
- From an effect with `trigger_event_silently` or `trigger_event_non_silently`.
- From `dynamic_historical_event`.

Confirmed effect form:

```paradox
trigger_event_non_silently = {
    id = zz_mymod_events.2
}
```

The 1.4.10 detail page for `trigger_event_silently` shows `trigger_event = { id = X }`. This is a conflict. Verify the exact silent form against `script_docs` before use.

## Localization keys

```yaml
l_english:
 zz_mymod_events.1.title: "A Royal Request"
 zz_mymod_events.1.desc: "Our court has received a request."
 zz_mymod_events.1.a: "Grant the request."
 zz_mymod_events.1.b: "Refuse."
```

- Localization files use UTF-8 with BOM and end with `_l_<language>.yml`.
- Use `$key$` to reuse another localization key.
- Use `[ROOT.GetCountry.Custom('zz_mymod_key')]` for custom localization.

## Anti-patterns

- Using an event ID without a namespace.
- Using an event ID integer of 0 or 10000 or more.
- Firing an event with a missing localization key.
- Saving a scope in `immediate` and reading it in a different event chain.
- Using `trigger_if` in `immediate` or an option effect block.
- Using `REPLACE:` or `INJECT:` on an event.
- Forgetting `fire_only_once = yes` on a `dynamic_historical_event`.
- Editing a base game event file directly.

Orientation: events are not a counted surface in the linked list pages. The v1.4.10 pack covers 256 on_actions and 1,662 effects that events use. Confirm event syntax against script_docs for the target patch.
