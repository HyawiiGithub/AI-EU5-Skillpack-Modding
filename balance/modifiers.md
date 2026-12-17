# Modifiers for Balance

Patch: EU5 1.4.10 (build 27086590).

## Static modifiers

Static modifiers are defined in `common/static_modifiers`, usually under `main_menu/`. They are added and removed by effects and provide AI and UI support.

```paradox
zz_mymod_golden_age = {
    game_data = {
        category = country
    }
    country_cabinet_efficiency = 0.1
    auto_conquer_at_war = yes
}
```

Rules:

- The right side must match the modifier type: a number or a boolean.
- A static modifier value can use a static script value. It cannot use a dynamic formula.
- Use `game_data = { category = country }` to set the scope category. Categories include `character`, `country`, `international_organization`, `location`, `mercenary`, `province`, `rebel`, `religion`, and `unit`.
- `decaying = yes` reduces the effect linearly as the modifier expires.
- Do not remove static modifiers that the game code uses as hooks.

## Applying and removing modifiers

```paradox
add_country_modifier = {
    name = zz_mymod_golden_age
    years = 10
    mode = add
}
```

Field-name warning: the 1.4.10 EU5 Wiki detail page shows `name =` for `add_country_modifier` and `add_location_modifier`. The Paradox Wiki shows `modifier =`. Verify the field name against `script_docs` for the target patch before shipping.

Modes:

| Mode | Behavior |
| --- | --- |
| `add` | Adds the modifier without changing duration. |
| `extend` | Extends the duration of an existing modifier. Default. |
| `replace` | Removes and reapplies for the full duration. |
| `add_and_extend` | Stacks the effect and extends the duration. |
| `set_to_largest` | Sets the size if the new size is larger. |
| `set_to_largest_and_extend` | Sets the larger size and extends the duration. |

Other fields: `size` multiplies the effect, `desc` replaces the duration description, and `recalculate_immediately = yes` forces an immediate update.

Removal:

```paradox
remove_country_modifier = zz_mymod_golden_age
```

## Localization

Static modifiers use:

- `STATIC_MODIFIER_NAME_<key>` for the name.
- `STATIC_MODIFIER_DESC_<key>` for the description. It can be empty.

```yaml
l_english:
 STATIC_MODIFIER_NAME_zz_mymod_golden_age: "Golden Age"
 STATIC_MODIFIER_DESC_zz_mymod_golden_age: "A period of confidence and growth."
```

## Auto modifiers

Auto modifiers are defined in `common/auto_modifiers`, usually under `in_game/`. They scale with a game value.

```paradox
zz_mymod_war_exhaustion_impact = {
    scales_with = war_exhaustion
    land_morale_modifier = -0.02
    naval_morale_modifier = -0.02
}
```

Rules:

- By default, auto modifiers are country modifiers in Country scope.
- Use `type = international_organization` and `category = international_organization` for an IO auto modifier. This is the only other supported type on the linked page.
- `requires_real = no` applies the modifier to non-real countries such as Pirate, Rebel, or Mercenary tags.
- `hide_effects = yes` hides the modifier.
- `limit` on an auto modifier has empirical restrictions: basic inequalities work, while `=`, `AND`, `OR`, and `NOT` may not. Use `potential_trigger` for full trigger support. This is empirical and must be verified for the target patch.
- The strength is calculated with `scales_with`.

Localization:

- `AUTO_MODIFIER_NAME_<key>`
- `AUTO_MODIFIER_DESC_<key>`

## Hook modifiers: do not remove

These static modifiers are hooks into game code. Do not remove or replace them:

`is_exiled`, `army_leaderless`, `navy_leaderless`, `in_combat`, `in_siege`, `is_blockading`, `is_army_levy`, `is_army_mercenary`, `is_army_regular`, `is_navy_levy`, `is_navy_mercenary`, `is_navy_regular`, `religious_unity`, `country_coastal_population`, `army_experience`, `navy_experience`, `average_literacy`, `army_maintenance_mod`, `army_maintenance_reverse_mod`, `navy_maintenance_mod`, `navy_maintenance_reverse_mod`, `fort_maintenance_reverse_mod`, `fort_maintenance_mod`, `colonial_maintenance_mod`, `exploration_maintenance_mod`, `diplomatic_maintenance_mod`, `recovery_motivation`, `call_for_peace`, `unsupported_cultures`.

## New modifier types

New modifier types can be defined in `common/modifier_type_definitions`, usually under `main_menu/`. They are referenced with the `modifier:` datalink. Confirm the exact definition syntax in `script_docs` before adding one.

## Balance patterns

### Temporary bonus

Use a static modifier with a fixed duration and `mode = add`. Do not stack it with `add_and_extend` unless the design needs stacking.

### Scaling penalty

Use an auto modifier with `scales_with` when the penalty should grow with a game value. Use `potential_trigger` for complex conditions.

### Cap stacking

If a modifier can be applied many times, cap the number of applications in the effect that applies it. Do not rely on the modifier system to cap it.

### Decaying modifier

Use `decaying = yes` when the effect should fade linearly over its duration.

## Anti-patterns

- Removing a hook modifier.
- Using a dynamic formula in a static modifier value.
- Using `name =` or `modifier =` without checking the target patch.
- Forgetting to localize `STATIC_MODIFIER_NAME_<key>` or `AUTO_MODIFIER_NAME_<key>`.
- Using complex logic in an auto modifier `limit` instead of `potential_trigger`.
- Stacking `add_and_extend` modifiers without a cap.
- Using a static modifier for a value that should scale with a game value.

Orientation: modifiers are not a counted wiki surface. The v1.4.10 pack covers 1,662 effects and 73 define groups that modifiers interact with. Confirm against script_docs for the target patch.
