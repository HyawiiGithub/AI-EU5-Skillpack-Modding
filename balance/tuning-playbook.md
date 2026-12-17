# Tuning Playbook

Patch: EU5 1.4.10 (build 27086590).

## Method

1. **State the target.** Write the desired behavior in one sentence. Example: "The AI should use the army funding action more often after 1500."
2. **Measure the baseline.** Find the current value, modifier, or define. Record the old value.
3. **Choose the surface.** Use the hierarchy below.
4. **Isolate the change.** Change one value or one modifier at a time.
5. **Test in a throwaway campaign.** Observe the behavior for enough time to see the effect.
6. **Compare.** Compare against the baseline. Record what changed and what did not.
7. **Document.** Write the old value, new value, reason, compatibility risk, and test status.
8. **Report.** Use the output contract in `SKILL.md`.

## Surface hierarchy

Use the first surface that can express the change.

| Priority | Surface | Use for |
| --- | --- | --- |
| 1 | Script value | Costs, rewards, thresholds, AI weights, durations, scaling factors |
| 2 | Static modifier | Temporary or permanent country, location, or character effects |
| 3 | Auto modifier | Effects that scale with a game value |
| 4 | Trigger or effect logic | Conditions and behavior changes |
| 5 | Define | Global constants that no script value or modifier exposes |
| 6 | Direct overwrite | Last resort. Document it. |

## Surface selection table

| Goal | Use | Avoid |
| --- | --- | --- |
| Make an action cheaper | Script value used by the action cost | Editing a define |
| Make a reward bigger | Script value used by the effect | Hardcoding a number in the event |
| Make war exhaustion hurt more | Auto modifier scaling with `war_exhaustion` | Editing a global define |
| Make a temporary bonus | Static modifier with a duration | Permanent script value change |
| Make the AI more willing | `ai_will_do` script value | Monthly on_action helper |
| Make the AI wait longer | `ai_tick_frequency` script value | `ai_tick = never` |
| Change a global scoring constant | Define, documented | Script value that does not exist |
| Change a base game value | New prefixed value | `REPLACE:` on a base value |

## Examples

### Economy

Goal: make the treasury reward scale with prestige.

```paradox
zz_mymod_treasury_reward = {
    value = 25
    add = {
        value = prestige
        divide = 10
    }
    max = 75
}
```

Use `zz_mymod_treasury_reward` in the event effect. Do not edit a define.

### Military

Goal: make war exhaustion reduce morale more.

```paradox
zz_mymod_war_exhaustion_impact = {
    scales_with = war_exhaustion
    land_morale_modifier = -0.03
    naval_morale_modifier = -0.03
}
```

Use an auto modifier. Do not remove a hook modifier.

### AI

Goal: make the AI use an action more often when rich.

```paradox
zz_mymod_ai_weight = {
    value = 10
    if = {
        limit = {
            gold >= 500
        }
        add = 20
    }
}
```

Use `ai_will_do = { value = zz_mymod_ai_weight }`. Keep hard requirements in `ai_prerequisite`.

### Diplomacy

Goal: make a peace deal threshold longer.

```paradox
NDiplomacy = {
    CALL_FOR_PEACE_THRESHOLD_MONTHS = 120   # Base game 60
}
```

Use a define only if no script value or modifier exposes the threshold. Document the old value, new value, reason, and compatibility risk.

## Testing

- Use a throwaway campaign. Do not test on a save you care about.
- Use a fixed start date and country for before and after runs.
- Observe the behavior for enough time to see the effect. Monthly and yearly effects need months or years.
- Read `error.log` after each run.
- Do not claim a speedup or a balance result without a measurement.
- If the game is not available, say so. A static review is not a playtest.

## Documentation template

```text
Change: <one sentence>
Surface: <script value, static modifier, auto modifier, define, or logic>
Old value: <value or "new value">
New value: <value>
Reason: <why this surface>
Compatibility risk: <mods or systems affected>
Tested: <what was checked and what was not>
```

## Anti-patterns

- Changing a define first.
- Changing several values at once.
- Claiming a balance result without a test.
- Overriding a base game script value.
- Removing a hook modifier.
- Using a static modifier for a scaling effect.
- Using a dynamic formula in a static modifier.
- Leaving the old value undocumented.
- Using an em dash or en dash in pack text. Use a hyphen or a colon.

Orientation: v1.4.10 has 1,296 script values (https://eu5wiki.org/script-values/) and 73 define groups (https://eu5wiki.org/defines/). Confirm against script_docs for the target patch.
