# Missions

Patch: EU5 1.4.10 (build 27086590).

The Mission modding page was last verified for 1.0. Confirm field names against `script_docs` for 1.4.10.

## File location

Missions live in `in_game/common/missions/` and use UTF-8 with BOM.

## Mission structure

```paradox
zz_mymod_trade_mission = {
    icon = zz_mymod_mission_icon
    repeatable = no
    player_playstyle = diplomatic

    visible = {
        game_has_missions_enabled = yes
        has_enabled_mission_trigger = {
            type = zz_mymod_trade_mission
        }
    }

    enabled = {
        current_year >= 1400
    }

    chance = 1000

    select_trigger = {
        looking_for_a = market
        target_flag = zz_mymod_target_market
        name = "zz_mymod_select_market"
    }

    on_start = {
        add_prestige = 5
    }

    on_completion = {
        add_prestige = 10
    }

    on_abort = {
        # Cleanup if the mission is abandoned.
    }

    zz_mymod_task_build_army = {
        icon = zz_mymod_task_icon
        requires = { }

        enabled = {
            army_size >= 20
        }

        duration = 0
        final = no

        on_completion = {
            add_military_power = 50
        }
    }

    zz_mymod_task_win_battle = {
        icon = zz_mymod_task_icon
        requires = {
            zz_mymod_task_build_army
        }

        enabled = {
            has_won_battle = yes
        }

        duration = 0
        final = yes

        on_completion = {
            add_prestige = 10
        }
    }
}
```

## Mission fields

- `icon`: icon identifier for the mission.
- `repeatable`: whether the mission can be done again.
- `player_playstyle`: `administrative`, `diplomatic`, or `military`.
- `visible`: conditions for the mission to appear.
- `enabled`: conditions for the mission to be available.
- `chance`: AI selection weight.
- `select_trigger`: optional target selection UI.
- `on_start`, `on_completion`, `on_abort`: effects.
- Tasks are defined inside the mission block.

## Task fields

- `icon`: icon identifier for the task.
- `requires`: list of prerequisite tasks.
- `visible`: when the task appears in the tree.
- `enabled`: conditions to complete the task.
- `bypass`: conditions to skip the task.
- `duration`: days required. `0` completes instantly.
- `final`: if yes, completing this task ends the mission.
- `highlight`: highlight locations on the map.
- `modifier_while_progressing`: modifiers applied during the duration countdown.
- `on_start`, `on_completion`, `on_persistent_completion`, `on_monthly`: effects.
- `select_trigger`: optional target selection when completing.

## Select trigger

```paradox
select_trigger = {
    looking_for_a = location|market|goods|character
    source = actor
    target_flag = scope_name
    name = "localization_key"
    none_available_msg_key = "no_options_key"
    column = {
        data = name|population|development
    }
    visible = { trigger }
    enabled = { trigger }
}
```

Rules:

- `looking_for_a` accepts `location`, `market`, `goods`, or `character` on the linked page.
- `target_flag` names the saved scope for the selected target.
- `name` is a localization key.
- `column` data accepts `name`, `population`, or `development` on the linked page.
- Confirm the exact `select_trigger` fields in `script_docs`.

## Playstyle categories

- `administrative`: economy and development.
- `diplomatic`: relations and expansion.
- `military`: war and conquest.

## Example from the linked page

The Mission modding page example uses `game_has_missions_enabled = yes`, `has_enabled_mission_trigger`, `army_size >= 10`, `has_won_battle = yes`, and `add_military_power = 50`. The example above is a prefixed version of that pattern.

## Anti-patterns

- Using a mission key without a unique prefix.
- Using a task name that collides with another mission's task.
- Forgetting `final = yes` on the last task.
- Using `duration = 0` when the task should take time.
- Using an unconfirmed field from a page last verified for 1.0.
- Forgetting localization for the mission, tasks, and select prompt.
- Editing a base game mission file directly.

Orientation: missions are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,968 triggers and 1,662 effects that missions use. Confirm mission syntax against script_docs for the target patch.
