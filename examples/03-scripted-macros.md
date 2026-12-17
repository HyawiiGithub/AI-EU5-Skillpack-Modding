# Example 03: Scripted Macros

Patch: EU5 1.4.10 (build 27086590).

This example shows a scripted trigger, a scripted effect with an argument, and inline macros in an event file.

## Scripted trigger

Path: `in_game/common/scripted_triggers/zz_mymod_triggers.txt`

```paradox
# Entry scope: Country.
# True when the country is a player country with enough gold and locations.
zz_mymod_ready_for_reform_trigger = {
    is_ai = no
    gold >= zz_mymod_treasury_threshold
    num_locations >= 5
}
```

## Scripted effect

Path: `in_game/common/scripted_effects/zz_mymod_effects.txt`

```paradox
# Entry scope: Country.
# Adds a scaled reward. The caller must pass amount.
zz_mymod_add_scaled_gold_effect = {
    add_gold = $amount$
    add_prestige = 5
}

# Entry scope: Country.
# Hidden bookkeeping with a custom tooltip.
zz_mymod_hidden_reward_effect = {
    hidden_effect = {
        add_gold = 25
    }
    custom_tooltip = zz_mymod_hidden_reward_tooltip
}
```

## Event file with calls and inline macros

Path: `in_game/events/zz_mymod_events.txt`

```paradox
namespace = zz_mymod_events

# Inline macros are visible only in this file.
scripted_trigger zz_mymod_inline_ready_trigger = {
    gold >= 100
}

scripted_effect zz_mymod_inline_reward_effect = {
    add_prestige = 5
}

zz_mymod_events.20 = {
    type = country_event
    title = zz_mymod_events.20.title
    desc = zz_mymod_events.20.desc

    trigger = {
        zz_mymod_ready_for_reform_trigger = yes
        zz_mymod_inline_ready_trigger = yes
    }

    option = {
        name = zz_mymod_events.20.a
        zz_mymod_add_scaled_gold_effect = {
            amount = 25
        }
        zz_mymod_inline_reward_effect = yes
        zz_mymod_hidden_reward_effect = yes
    }
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_events.20.title: "A Reform Opportunity"
 zz_mymod_events.20.desc: "Our advisors are ready to discuss reform."
 zz_mymod_events.20.a: "Begin the reform."
 zz_mymod_hidden_reward_tooltip: "The treasury covers the initial costs."
```

## Notes

- Scripted triggers and effects are macros. They run in the scope of the caller.
- Call a scripted trigger or effect with `= yes`.
- Arguments use `$name$` in the definition and `name = value` at the call site.
- Arguments are literal text replacement. Do not pass a dynamic variable value where a raw integer is required.
- Inline macros are visible only in the event file where they are defined. Their names cannot overlap with global macros.
- `hidden_effect` hides the auto tooltip. `custom_tooltip` shows a clean localization line.
- Do not use `INJECT:` on a scripted trigger or effect. It overwrites the original.

## What to check

- The event fires only when both the global and inline triggers are true.
- The option adds 25 gold, 5 prestige from the inline macro, 5 prestige from the global macro, and 25 hidden gold.
- The tooltip shows the custom line and does not show the hidden gold.
- No name conflict error appears in `error.log`.

Orientation: v1.4.10 has 1,077 scripted triggers (https://eu5wiki.org/scripted-triggers/) and 586 scripted effects (https://eu5wiki.org/scripted-effects/). Confirm against script_docs for the target patch.
