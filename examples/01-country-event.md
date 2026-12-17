# Example 01: Country Event

Patch: EU5 1.4.10 (build 27086590).

This example shows a country event with a trigger, an `immediate` block, two options, an `after` block, and localization.

## Event file

Path: `in_game/events/zz_mymod_events.txt`

```paradox
namespace = zz_mymod_events

zz_mymod_events.1 = {
    type = country_event
    title = zz_mymod_events.1.title
    desc = zz_mymod_events.1.desc
    historical_info = zz_mymod_events.1.historical_info

    # Only the player sees this event, and only after 1400.
    trigger = {
        is_ai = no
        current_year >= 1400
        gold >= zz_mymod_treasury_threshold
    }

    # Save the capital before the event is shown so localization can use it.
    immediate = {
        capital ?= {
            save_scope_as = zz_mymod_capital
        }
    }

    option = {
        name = zz_mymod_events.1.a
        historical_option = yes
        ai_will_select = {
            value = 100
        }
        add_gold = zz_mymod_treasury_cost_negative
        add_prestige = zz_mymod_treasury_prestige
        set_variable = {
            name = zz_mymod_treasury_paid
            value = yes
        }
    }

    option = {
        name = zz_mymod_events.1.b
        ai_will_select = {
            value = 30
        }
        add_stability = 1
    }

    after = {
        # Runs after either option is selected.
        if = {
            limit = {
                has_variable = zz_mymod_treasury_paid
            }
            add_legitimacy = 2
        }
    }
}
```

## Script values used

Path: `main_menu/common/script_values/zz_mymod_values.txt`

```paradox
zz_mymod_treasury_threshold = 200

zz_mymod_treasury_cost = 25

zz_mymod_treasury_cost_negative = {
    value = 0
    subtract = zz_mymod_treasury_cost
}

zz_mymod_treasury_prestige = 10
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_events.1.title: "A Royal Request"
 zz_mymod_events.1.desc: "Our court has received a request from [ROOT.GetCountry.Custom('zz_mymod_ruler_residence')]."
 zz_mymod_events.1.historical_info: "A request from the court."
 zz_mymod_events.1.a: "Grant the request."
 zz_mymod_events.1.b: "Refuse."
```

## Notes

- The event ID is `zz_mymod_events.1`. The namespace must match the file's `namespace`.
- `is_ai = no` is a Country trigger. This event is player-only.
- `capital ?= { ... }` guards the capital. The saved scope is `scope:zz_mymod_capital`.
- `add_gold` uses a negative script value. The value is defined with `subtract` so the sign is explicit.
- `historical_option = yes` makes the AI pick option A when Historical AI is enabled.
- `ai_will_select` uses a script value.
- The `after` block runs after the option. It checks the variable set by option A and adds 2 legitimacy. Option B does not set the variable, so the `after` block does nothing for option B.
- The localization uses `ROOT.GetCountry.Custom('zz_mymod_ruler_residence')`. The custom localization must exist and use `type = country`. See `reference/custom-localization.md`.
- The localization file must use UTF-8 with BOM and end with `_l_english.yml`.

## What to check

- The event fires only for a player country with at least 200 gold after 1400.
- The title, description, and both options show localized text.
- Option A subtracts 25 gold and adds 10 prestige.
- Option B adds 1 stability.
- No error appears in `error.log`.

Orientation: events are not a counted surface in the linked list pages. The v1.4.10 pack covers 256 on_actions and 1,662 effects that events use. Confirm event syntax against script_docs for the target patch.
