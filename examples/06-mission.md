# Example 06: Mission

Patch: EU5 1.4.10 (build 27086590).

This example shows a mission with two tasks, a select trigger, and completion rewards. The Mission modding page was last verified for 1.0, so confirm field names against `script_docs` for 1.4.10.

## Mission file

Path: `in_game/common/missions/zz_mymod_missions.txt`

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

    # AI weight to pick this mission.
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

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 zz_mymod_trade_mission: "Secure the Trade Routes"
 zz_mymod_trade_mission_desc: "Build an army and win a battle to secure our trade."
 zz_mymod_task_build_army: "Build an Army"
 zz_mymod_task_build_army_desc: "Reach an army size of 20."
 zz_mymod_task_win_battle: "Win a Battle"
 zz_mymod_task_win_battle_desc: "Win a battle with our army."
 zz_mymod_select_market: "Select a market"
```

## Notes

- Missions live in `in_game/common/missions/` and use UTF-8 with BOM.
- `visible` controls when the mission appears. `enabled` controls when it is available.
- `chance` is the AI selection weight.
- `select_trigger` lets the player choose a target. `looking_for_a` accepts `location`, `market`, `goods`, or `character` on the linked page.
- `requires` lists prerequisite tasks.
- `duration = 0` completes instantly when `enabled` is true.
- `final = yes` ends the mission when the task completes.
- `on_persistent_completion` also runs for `select_trigger` targets. Confirm its behavior in `script_docs`.
- The Mission modding page was last verified for 1.0. Confirm `game_has_missions_enabled`, `has_enabled_mission_trigger`, `has_won_battle`, and `add_military_power` against `script_docs` for 1.4.10.

## What to check

- The mission appears when missions are enabled.
- The first task completes when army size reaches 20.
- The second task completes after a battle win and ends the mission.
- The mission title, description, task names, and select prompt show localized text.
- No error appears in `error.log`.

Orientation: missions are not a counted surface in the linked list pages. The v1.4.10 pack covers 1,968 triggers and 1,662 effects that missions use. Confirm mission syntax against script_docs for the target patch.
