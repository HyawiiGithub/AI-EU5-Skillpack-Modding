# AI Fields

Patch: EU5 1.4.10 (build 27086590).

## Fields

The Paradox Wiki Action modding page documents four AI fields for actions.

| Field | Type | Meaning |
| --- | --- | --- |
| `ai_will_do` | script value | AI willingness weight. It has access to the interaction target scopes and `scope:actor`. |
| `ai_tick` | keyword | When the AI evaluates the action: `daily`, `monthly`, or `never`. |
| `ai_tick_frequency` | script value | Interval between AI checks after the tick type is chosen. |
| `ai_prerequisite` | trigger block | Hard gate. The AI does not consider the action unless this is true. |

## Example

```paradox
zz_mymod_fund_army_action = {
    # ... potential, allow, effect ...

    ai_prerequisite = {
        current_year >= 1400
        gold >= 200
    }

    ai_tick = monthly

    ai_tick_frequency = {
        value = 12
        if = {
            limit = {
                current_year >= 1500
            }
            value = 1
        }
    }

    ai_will_do = {
        value = 10
        if = {
            limit = {
                gold >= 500
            }
            add = 20
        }
        if = {
            limit = {
                scope:actor.is_ai = yes
            }
            multiply = 1.5
        }
    }
}
```

## Rules

- Use `ai_prerequisite` for hard requirements. Do not hide hard requirements only inside `ai_will_do`.
- Use `ai_tick = never` for player-only actions or actions the AI must not evaluate.
- Use `ai_tick = daily` only for actions that must react within a day. It costs more performance.
- Use `ai_tick = monthly` for most strategic actions.
- Use `ai_tick_frequency` to slow checks over time or speed them up in a later age.
- `ai_will_do` is a weight, not a boolean. Return 0 to disable, positive values to encourage, and negative values to discourage where the action system supports it.
- In `ai_will_do`, use `scope:actor` for actor checks, for example `scope:actor.is_ai = yes`.
- Do not duplicate an action's select and effect flow in a monthly on_action helper. Prefer action-native AI.
- Test AI behavior in a throwaway campaign with an AI country. A high weight does not prove the AI can afford or use the action.
- There is also a trigger named `ai_will_do` (none/any) that reads the AI evaluation score of a generic action for a country. Confirm its syntax in `script_docs` before use.

## Anti-patterns

- Using `ai_will_do` as the only gate for a hard requirement.
- Setting `ai_tick = daily` for every action.
- Using a fixed `ai_tick_frequency` when the interval should change by age or situation.
- Copying a player-only action into an AI helper on_action.
- Assuming the AI will use an action because the weight is high.
- Using an unconfirmed AI field name from another game.

Orientation: AI fields are not a counted wiki surface. The v1.4.10 Action modding page documents these four fields; the pack also covers 256 on_actions and 1,662 effects. Confirm AI field behavior against script_docs for the target patch.
