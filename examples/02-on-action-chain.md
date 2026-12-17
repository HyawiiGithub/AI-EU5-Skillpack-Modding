# Example 02: On_Action Chain

Patch: EU5 1.4.10 (build 27086590).

This example subscribes to `monthly_country_pulse`, runs a prefixed on_action, and fires a country event once per country.

## On_action file

Path: `in_game/common/on_actions/zz_mymod_on_actions.txt`

```paradox
# Append our on_action to the vanilla monthly country pulse.
# Do not replace the vanilla file.
monthly_country_pulse = {
    on_actions = {
        zz_mymod_monthly_country_pulse
    }
}

zz_mymod_monthly_country_pulse = {
    # monthly_country_pulse has Country expected scope.
    trigger = {
        is_ai = no
        current_year >= 1400
        NOT = {
            has_variable = zz_mymod_chain_done
        }
    }

    effect = {
        # Fire the event. The event sets the variable in its immediate block.
        trigger_event_non_silently = {
            id = zz_mymod_events.10
        }
    }
}
```

## Event file

Path: `in_game/events/zz_mymod_events.txt`

```paradox
namespace = zz_mymod_events

zz_mymod_events.10 = {
    type = country_event
    title = zz_mymod_events.10.title
    desc = zz_mymod_events.10.desc

    trigger = {
        is_ai = no
        current_year >= 1400
        NOT = {
            has_variable = zz_mymod_chain_done
        }
    }

    immediate = {
        # Set the variable on the country so the on_action stops firing.
        set_variable = {
            name = zz_mymod_chain_done
            value = yes
        }

        # Save the capital for the option.
        capital ?= {
            save_scope_as = zz_mymod_capital
        }
    }

    option = {
        name = zz_mymod_events.10.a
        add_prestige = 5
        add_gold = 10
    }

    option = {
        name = zz_mymod_events.10.b
        add_stability = 1
    }
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_events.10.title: "A Monthly Opportunity"
 zz_mymod_events.10.desc: "Our monthly council has a proposal."
 zz_mymod_events.10.a: "Accept the proposal."
 zz_mymod_events.10.b: "Keep the peace."
```

## Notes

- `monthly_country_pulse` has Country expected scope and is fired from code. Confirm on the on_action detail page.
- The subscription uses `on_actions = { ... }`. Do not replace the vanilla on_action file.
- The custom on_action name uses the `zz_mymod_` prefix.
- The on_action `effect` block and the fired event run concurrently. Do not set a variable in the on_action `effect` block and read it in the event. Set the variable in the event's `immediate` block instead.
- The event trigger repeats the variable check so the event does not fire twice if another source calls it.
- `NOT = { has_variable = ... }` is a confirmed trigger pattern.
- `trigger_event_non_silently = { id = ... }` is the confirmed event-firing effect form. The silent form has a field conflict on the 1.4.10 wiki; verify it in `script_docs` before use.

## What to check

- The event fires once per player country after 1400.
- The event does not fire again after the variable is set.
- The on_action does not replace the vanilla monthly pulse.
- No error appears in `error.log`.

Orientation: v1.4.10 has 256 on_actions, 177 fired from code (https://eu5wiki.org/on-actions/). Confirm against script_docs for the target patch.
