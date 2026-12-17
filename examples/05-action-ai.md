# Example 05: Action with AI

Patch: EU5 1.4.10 (build 27086590).

This example shows a generic action with `potential`, `allow`, `effect`, and the four AI fields.

## Action file

Path: `in_game/common/generic_actions/zz_mymod_actions.txt`

```paradox
zz_mymod_fund_army_action = {
    # owncountry is the default action type. It needs no recipient.
    type = owncountry

    # Visible when the country exists and the age is at least 1400.
    potential = {
        current_year >= 1400
    }

    # Clickable when the country can pay.
    allow = {
        gold >= zz_mymod_fund_army_cost
    }

    effect = {
        add_gold = zz_mymod_fund_army_cost_negative
        add_army_tradition = zz_mymod_fund_army_tradition
    }

    # Hard gate for the AI. The AI does not consider the action unless this is true.
    ai_prerequisite = {
        current_year >= 1400
        gold >= zz_mymod_fund_army_cost
    }

    # The AI evaluates this action monthly.
    ai_tick = monthly

    # Check every 12 months before 1500, then every month.
    ai_tick_frequency = {
        value = 12
        if = {
            limit = {
                current_year >= 1500
            }
            value = 1
        }
    }

    # Weight. Higher values make the AI more willing to use the action.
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

## Script values

Path: `main_menu/common/script_values/zz_mymod_values.txt`

```paradox
zz_mymod_fund_army_cost = 50

zz_mymod_fund_army_cost_negative = {
    value = 0
    subtract = zz_mymod_fund_army_cost
}

zz_mymod_fund_army_tradition = 5
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_fund_army_action: "Fund the Army"
 zz_mymod_fund_army_action_desc: "Spend gold to improve army tradition."
```

## Notes

- Generic actions live in `in_game/common/generic_actions/` and use UTF-8 with BOM.
- `potential` controls visibility. `allow` controls whether the action can be used. `effect` runs on use.
- `ai_prerequisite` is a hard gate. Do not hide hard requirements only inside `ai_will_do`.
- `ai_tick` accepts `daily`, `monthly`, or `never`.
- `ai_tick_frequency` is a script value. It controls the interval between AI checks.
- `ai_will_do` is a weight, not a boolean. It has access to the interaction target scopes and `scope:actor`.
- A generic action needs localization keys `<key>` and `<key>_desc`.
- A generic action also needs a message key such as `PERFORM_<key>_ACTION` or `WE_PERFORM_<key>_ACTION`. Confirm the message setup in `script_docs` before shipping.
- `type = owncountry` is the default and needs no recipient. Other action types are listed on the Action modding page.

## What to check

- The action appears for a country after 1400.
- The action is disabled when gold is below 50.
- Using the action subtracts 50 gold and adds 5 army tradition.
- The AI considers the action monthly and uses it more often when rich.
- The title and description show localized text.
- No error appears in `error.log`.

Orientation: AI fields are not a counted wiki surface. The v1.4.10 Action modding page documents these four fields; the pack also covers 256 on_actions and 1,662 effects. Confirm AI field behavior against script_docs for the target patch.
