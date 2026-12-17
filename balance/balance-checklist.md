# Balance Checklist

Patch: EU5 1.4.10 (build 27086590).

## Before writing

- [ ] The target patch is confirmed. Default is 1.4.10.
- [ ] The balance goal is stated in one sentence.
- [ ] The baseline value is recorded.
- [ ] The surface is chosen with the hierarchy: script value, static modifier, auto modifier, logic, define, direct overwrite.
- [ ] The change is isolated to one value or one modifier.
- [ ] The prefix is unique: `zz_mymod_`.
- [ ] No base game script value is overridden.
- [ ] No define is overridden unless no script value or modifier can do the job.
- [ ] No hook modifier is removed.
- [ ] The test plan is written.

## Writing

- [ ] Every tunable number is in a named script value.
- [ ] The script value is calculated in the intended scope.
- [ ] The formula order is left to right and top to bottom.
- [ ] The formula does not use `random_`.
- [ ] The formula does not loop.
- [ ] The value has at most 5 decimal places.
- [ ] Static modifiers use static script values only.
- [ ] Auto modifiers use `scales_with` and a confirmed game value.
- [ ] Auto modifier `limit` uses only confirmed simple conditions, or uses `potential_trigger`.
- [ ] Modifier localization keys exist: `STATIC_MODIFIER_NAME_<key>`, `STATIC_MODIFIER_DESC_<key>`, `AUTO_MODIFIER_NAME_<key>`, `AUTO_MODIFIER_DESC_<key>`.
- [ ] Modifier apply effects use the confirmed field name for the target patch.
- [ ] Define overrides are in `loading_screen/common/defines/`.
- [ ] Define overrides use single-value replacement.
- [ ] No define override affects save format, map generation, or engine limits.
- [ ] No em dash or en dash is used in pack text.

## After writing

- [ ] Every changed value is documented with old value, new value, reason, compatibility risk, and test status.
- [ ] Every define override is documented in the mod README.
- [ ] Every base script value override is documented in the mod README.
- [ ] The mod README lists the target patch.
- [ ] The mod README lists what was tested and what was not tested.
- [ ] The mod loads without a parse error.
- [ ] `error.log` has no new errors.
- [ ] The change is observed in a throwaway campaign.
- [ ] The result is compared against the baseline.
- [ ] The report follows the output contract in `SKILL.md`.
- [ ] The report does not claim a balance result that was not observed.

## Testing

- [ ] Use a throwaway campaign.
- [ ] Use a fixed start date and country for before and after runs.
- [ ] Observe long enough for monthly and yearly effects.
- [ ] Record the old value and the new value.
- [ ] Record what changed and what did not.
- [ ] Do not claim a speedup without a measurement.
- [ ] If the game is not available, say so.

## Stop conditions

Stop and report if:

- The value is controlled by a define that affects save format or engine limits.
- The change requires removing a hook modifier.
- The change requires overriding a base game script value without documentation.
- The change requires a dynamic formula in a static modifier.
- The change requires an unconfirmed modifier type or field name.
- The change cannot be tested and the user needs a verified result.
