# Defines for Balance

Patch: EU5 1.4.10 (build 27086590).

## What defines are

Defines are game constants grouped by category. The linked 1.4.10 wiki lists 73 define groups, such as `NAI` (853 values), `NDiplomacy` (346 values), `NMapColors` (238 values), `NCountry` (142 values), and `NEconomy` (109 values).

Defines are read-only by default. They are not a tuning surface for normal mods.

## Read-only stance

- Prefer script values, triggers, effects, and modifier types before touching a define.
- Do not override a define when a script value or scripted rule can express the change.
- Do not override defines that affect loading, save format, map generation, or engine limits.
- Every define override is a compatibility risk. Other mods may read the same constant.
- If a define override is required, document it in the mod README.

## Override path and syntax

To modify a define, create a file in `loading_screen/common/defines/` that loads after the base game files, for example `zz_mymod_defines.txt`.

```paradox
NCountry = {
    COUNTRIES_GETTING_SCORE = 12   # Base game 8; number of top countries that gain score
}

NDiplomacy = {
    CALL_FOR_PEACE_THRESHOLD_MONTHS = 120   # Base game 60
}
```

Defines use a single-value replacement mechanic. You can replace one value in a category without replacing the whole category.

```paradox
NSomeCategory = {
    A_SINGLE_DEFINE = X
}
```

## Examples from the linked pages

Paradox Wiki examples:

- `NCountry`: `COUNTRIES_GETTING_SCORE` base 8, example 12.
- `NDiplomacy`: `CALL_FOR_PEACE_THRESHOLD_MONTHS` base 60, example 120.

1.4.10 EU5 Wiki examples from the `NAI` group (display names; verify exact key spelling in `script_docs`):

- `USE_REGULARS_IN_WAR_WEIGHT_MULT` = 10
- `USE_LEVIES_IN_WAR_WEIGHT_MULT` = 5
- `USE_MERCENARIES_IN_WAR_WEIGHT_MULT` = 1
- `AI_HEAVY_DEBT_THRESHOLD` = 0.75
- `AI_EAGER_COLONIZER_TAGS` = SWE, POR, KUR
- `AI_COLONIAL_CHARTER_TICK_MONTHS` = 6

## Override documentation rule

Every define override must be documented in the mod README:

```text
Define group: <group>
Define key: <key>
Vanilla value: <value>
New value: <value>
Reason: <why a script value or trigger cannot do this>
Compatibility risk: <mods or systems that read the same define>
Tested: <what was checked>
```

## Balance patterns

### Prefer a script value

If the request is "make the reward bigger", change the script value that the effect uses. Do not change a global define.

### Prefer a modifier

If the request is "make war exhaustion hurt more", use an auto modifier or a static modifier. Do not change a global define unless the define is the only source of the value.

### Use a define only for a global constant

Use a define when the value is a global constant that no script value or modifier exposes. Document the old value, the new value, the reason, and the compatibility risk.

## Anti-patterns

- Using a define as the first tuning knob.
- Overriding a whole define category when one value is needed.
- Overriding a define without documenting the old value and the reason.
- Overriding a define that affects save format or engine limits.
- Guessing the key spelling from the display name. Verify in `script_docs`.
- Putting a define override in `in_game/` instead of `loading_screen/`.
- Using a define override to fix a problem that a script value can solve.

Orientation: v1.4.10 has 73 define groups (https://eu5wiki.org/defines/). Confirm against script_docs for the target patch.
