# Example 09: Modifier and Localization

Patch: EU5 1.4.10 (build 27086590).

This example shows a static modifier, an auto modifier, the effects that apply them, and the localization keys.

## Static modifier

Path: `main_menu/common/static_modifiers/zz_mymod_static_modifiers.txt`

```paradox
zz_mymod_golden_age = {
    game_data = {
        category = country
    }
    country_cabinet_efficiency = 0.1
    auto_conquer_at_war = yes
}
```

## Auto modifier

Path: `in_game/common/auto_modifiers/zz_mymod_auto_modifiers.txt`

```paradox
zz_mymod_war_exhaustion_impact = {
    scales_with = war_exhaustion
    land_morale_modifier = -0.02
    naval_morale_modifier = -0.02
}
```

## Applying the static modifier

```paradox
# Country scope.
# Field-name warning: the 1.4.10 EU5 Wiki detail page shows name =.
# The Paradox Wiki shows modifier =. Verify against script_docs for the target patch.
add_country_modifier = {
    name = zz_mymod_golden_age
    years = 10
    mode = add
}
```

```paradox
# Location scope.
# Same field-name warning as above.
add_location_modifier = {
    name = zz_mymod_golden_age
    years = 10
    mode = add
}
```

## Localization

Path: `in_game/localization/english/zz_mymod_l_english.yml`

```yaml
l_english:
 STATIC_MODIFIER_NAME_zz_mymod_golden_age: "Golden Age"
 STATIC_MODIFIER_DESC_zz_mymod_golden_age: "A period of confidence and growth."
 AUTO_MODIFIER_NAME_zz_mymod_war_exhaustion_impact: "War Exhaustion Impact"
 AUTO_MODIFIER_DESC_zz_mymod_war_exhaustion_impact: "War exhaustion reduces morale."
```

## Tooltip usage

The GUI data functions page names `ShowModifier('name')` and `ShowAutoModifierEffect('name')` for tooltips. Confirm the exact function form for the target patch.

```text
[ShowModifier('zz_mymod_golden_age')]
[ShowAutoModifierEffect('zz_mymod_war_exhaustion_impact')]
```

## Notes

- Static modifiers live in `common/static_modifiers`, usually under `main_menu/`.
- Auto modifiers live in `common/auto_modifiers`, usually under `in_game/`.
- Static modifier values can use static script values. They cannot use dynamic formulas.
- Do not remove static modifiers that the game code uses as hooks. See `reference/modifiers.md` for the list.
- Auto modifiers scale with a game value. `limit` has empirical restrictions; use `potential_trigger` for full trigger support.
- Localization keys for static modifiers are `STATIC_MODIFIER_NAME_<key>` and `STATIC_MODIFIER_DESC_<key>`.
- Localization keys for auto modifiers are `AUTO_MODIFIER_NAME_<key>` and `AUTO_MODIFIER_DESC_<key>`.
- The `add_country_modifier` and `add_location_modifier` field name is a conflict between the two wikis. Verify it before shipping.

## What to check

- The static modifier applies for 10 years and shows its name and description.
- The auto modifier scales with war exhaustion and shows its name and description.
- The tooltip functions show the modifier text.
- No error appears in `error.log`.

Orientation: modifiers are not a counted wiki surface. The v1.4.10 pack covers 1,662 effects and 73 define groups that modifiers interact with. Confirm against script_docs for the target patch.
