# Actions and AI

Patch: EU5 1.4.10 (build 27086590).

## Action types

Generic actions live in `in_game/common/generic_actions/` and use UTF-8 with BOM.

| Action type | Recipient | Expected recipient scope |
| --- | --- | --- |
| `owncountry` | Forbidden | Does not apply. Default. |
| `parliament` | Forbidden | Does not apply. |
| `religious` | Required | religion |
| `religiousfaction` | Required | religion |
| `location` | Required | location |
| `internationalorganization` | Required | international_organization |
| `internationalorganizationparliament` | Required | international_organization |
| `situation` | Required | situation |
| `disaster` | Required | disaster |

## Common fields

- `potential`: trigger block. Controls visibility.
- `allow`: trigger block. Controls whether the action can be used.
- `effect`: effect block. Runs on use.
- `type`: action type. `owncountry` is the default.
- `message`: message type key.
- `price`: a price key from `common/prices`.
- `price_modifier`: script value.
- `cooldown`: cooldown block with a `type` string. Actions that share the string share a cooldown.

## AI fields

| Field | Type | Meaning |
| --- | --- | --- |
| `ai_will_do` | script value | AI willingness weight. It has access to the interaction target scopes and `scope:actor`. |
| `ai_tick` | keyword | `daily`, `monthly`, or `never`. |
| `ai_tick_frequency` | script value | Interval between AI checks. |
| `ai_prerequisite` | trigger block | Hard gate. The AI does not consider the action unless this is true. |

Example:

```paradox
zz_mymod_fund_army_action = {
    type = owncountry

    potential = {
        current_year >= 1400
    }

    allow = {
        gold >= zz_mymod_fund_army_cost
    }

    effect = {
        add_gold = zz_mymod_fund_army_cost_negative
        add_army_tradition = zz_mymod_fund_army_tradition
    }

    ai_prerequisite = {
        current_year >= 1400
        gold >= zz_mymod_fund_army_cost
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
                scope:actor.is_ai = yes
            }
            multiply = 1.5
        }
    }
}
```

## Automation AI

Automation uses its own fields:

- `automation_tick_frequency`
- `automation_tick`
- `player_automated_category`

Automated system keys: `finances`, `research`, `trade`, `productionmethods`, `laws`, `cabinet`, `governmentreforms`, `parliament`, `estates`, `exploration`, `colonies`, `cultureacceptance`, `religiousdoctrines`, `buildings`, `closebuildings`, `subsidizebuildings`, `destroybuildings`, `destroyestatebuildings`, `rgo`, `armybuilder`, `navybuilder`, `diplomacy`, `rivals`, `replacegenerals`, `replaceadmirals`.

## Interaction targets and optimization

- `source_ai_override` and `source_flags_ai_override` override behavior for AI calculations.
- `pre_evaluation_sort_value` is a script value that sets the AI sort order. Use it with `pre_evaluation_number_to_evaluate_fully`.
- `ai_override_value` makes the AI evaluate only one script value.
- `ai_limit_per_check` limits how many countries the AI uses a country interaction on per month.

## Generic action localization and messages

- Localization keys: `<key>` and `<key>_desc`.
- Message keys: `PERFORM_<key>_ACTION` or `WE_PERFORM_<key>_ACTION`. `OTHER_PERFORMS_<key>_ACTION` is optional.
- Confirm the message setup in `script_docs`.

## Using actions in GUI

Widgets that inherit from `action_button` can use `left_action`, `left_click_and_hold_action`, `right_action`, and `right_click_and_hold_action`.

```paradox
action_button_default = {
    size = { 115 30 }
    title = "OFFERMILACCTITLE"
    description = "OFFERMILACCDESC"
    actor = "[ForeignCountryView.GetPlayer]"
    recipient = "[ForeignCountryView.GetCountry]"
    left_action = {
        action_name = "invite_to_international_organization"
        action_direction = "offer"
    }
}
```

The global function `PerformGenericAction( Arg0 )` can also use actions.

## Anti-patterns

- Using `ai_will_do` as the only gate for a hard requirement.
- Setting `ai_tick = daily` for every action.
- Using a fixed `ai_tick_frequency` when the interval should change by age or situation.
- Copying a player-only action into an AI helper on_action.
- Assuming the AI will use an action because the weight is high.
- Forgetting `<key>` and `<key>_desc` localization.
- Forgetting the message key.
- Using an unconfirmed action type or field.

Orientation: AI fields are not a counted wiki surface. The v1.4.10 Action modding page documents these four fields; the pack also covers 256 on_actions and 1,662 effects. Confirm AI field behavior against script_docs for the target patch.
