# Scripted Triggers and Effects

Patch: EU5 1.4.10 (build 27086590).

## Macros

Scripted triggers and scripted effects are macros. A macro is equivalent to copying its body to the call site. Use them to keep repeated logic in one place.

- Scripted triggers live in `in_game/common/scripted_triggers/`.
- Scripted effects live in `in_game/common/scripted_effects/`.
- Both use UTF-8 with BOM.

## Definition and call

A scripted trigger is a trigger block with a name. A scripted effect is an effect block with a name.

```paradox
# in_game/common/scripted_triggers/zz_mymod_triggers.txt
zz_mymod_has_treasury_trigger = {
    gold >= zz_mymod_treasury_threshold
}
```

```paradox
# in_game/common/scripted_effects/zz_mymod_effects.txt
zz_mymod_pay_treasury_bonus_effect = {
    add_gold = zz_mymod_treasury_reward
    add_prestige = zz_mymod_treasury_prestige
}
```

Call a scripted trigger or effect by name with `= yes`:

```paradox
trigger = {
    zz_mymod_has_treasury_trigger = yes
}
```

```paradox
effect = {
    zz_mymod_pay_treasury_bonus_effect = yes
}
```

## Arguments

Scripted triggers and effects support arguments with `$name$`. Arguments are literal text replacement.

```paradox
# Definition
zz_mymod_add_scaled_gold_effect = {
    add_gold = $amount$
}
```

```paradox
# Call
zz_mymod_add_scaled_gold_effect = {
    amount = 25
}
```

Rules:

- Every argument in the definition must be provided at the call site.
- Argument names are case sensitive.
- Arguments are text replacement. Do not pass a dynamic variable value where a raw integer is required.
- Keep argument names short and prefixed when they could collide.

## Naming prefix rule

Use a unique prefix for every scripted trigger and effect.

- Good: `zz_mymod_has_treasury_trigger`, `zz_mymod_pay_treasury_bonus_effect`.
- Bad: `has_treasury`, `pay_bonus`.

Vanilla examples from the linked pages: `capital_in_old_world_trigger`, `change_gold_effect`.

Prefix rules:

- Use the same mod prefix as files and other script keys.
- End triggers with `_trigger` and effects with `_effect` when it improves readability.
- Do not reuse a vanilla scripted trigger or effect name.
- Do not use `INJECT:` on a scripted trigger or scripted effect. It overwrites the original instead of appending.

## Scope matching

A scripted trigger or effect has no separate scope declaration. Its scope is the scope of the caller. Every trigger or effect inside the body must be valid in that scope.

```paradox
# Country-scope scripted trigger
zz_mymod_is_ready_for_reform_trigger = {
    is_ai = no
    gold >= 200
    num_locations >= 5
}
```

```paradox
# Called from a Country event
trigger = {
    zz_mymod_is_ready_for_reform_trigger = yes
}
```

If the body re-scopes, the caller does not need to be in the inner scope, but the entry scope must support the first scope link.

```paradox
# Country-scope trigger that checks the capital
zz_mymod_capital_is_coastal_trigger = {
    capital ?= {
        is_coastal = yes
    }
}
```

Rules:

- Document the expected entry scope in a comment at the top of the macro.
- Do not call a Country-scope macro from Location scope.
- Guard optional scopes inside the macro, not only at the call site.
- Keep macros small. A macro that mixes Country, Location, and Character scopes is hard to audit.

## Inline scripted triggers and effects

Event files can define inline macros for use in that file only.

```paradox
namespace = zz_mymod_events

scripted_trigger zz_mymod_inline_ready_trigger = {
    gold >= 100
}

scripted_effect zz_mymod_inline_reward_effect = {
    add_prestige = 5
}
```

Rules:

- Inline macros are only visible in the file where they are defined.
- Their names cannot overlap with global scripted triggers or effects. A name conflict raises an error.
- Use the same prefix rule as global macros.

## Tooltips

By default, a scripted trigger or effect shows the same tooltip as if its body were written in place. You can override this with `effect_localization` and `trigger_localization`, or hide the auto tooltip with `hidden_effect`, `hidden_trigger`, `custom_tooltip`, or `custom_description`.

```paradox
zz_mymod_hidden_reward_effect = {
    hidden_effect = {
        add_gold = 25
    }
    custom_tooltip = zz_mymod_hidden_reward_tooltip
}
```

Rules:

- Use `hidden_effect` for internal bookkeeping that should not appear in tooltips.
- Use `custom_tooltip` for a clean player-facing line.
- Make sure the localization key exists and matches the scope.

## Anti-patterns

- Reusing a vanilla scripted trigger or effect name.
- Using `INJECT:` on a scripted trigger or effect.
- Calling a Country-scope macro from Location scope.
- Leaving `scope:x` unguarded inside a macro.
- Passing a dynamic value as a literal argument.
- Hiding a required condition inside a hidden trigger.
- Creating a macro for a single one-line effect that is used once.

Orientation: v1.4.10 has 1,077 scripted triggers (https://eu5wiki.org/scripted-triggers/) and 586 scripted effects (https://eu5wiki.org/scripted-effects/). Confirm against script_docs for the target patch.
