# Balance Guide

Patch: EU5 1.4.10 (build 27086590).

This folder covers script values, defines, static and auto modifiers, and the tuning method.

## Routing

| Request | Read |
| --- | --- |
| Change a cost, reward, threshold, or AI weight | `balance/script-values.md` |
| Change a global constant | `balance/defines.md` |
| Add a temporary or scaling modifier | `balance/modifiers.md` |
| Decide which surface to use | `balance/tuning-playbook.md` |
| Check balance work before reporting | `balance/balance-checklist.md` |
| Copy a sample | `balance/examples/` |

## Core rules

- Put numeric tuning in script values. R7.
- Do not override a base game script value. Create a prefixed value.
- Do not override a define when a script value or modifier can do the job.
- Document every define override and every base script value override.
- Do not remove static modifiers that the game code uses as hooks.
- Static modifier values can use static script values only. They cannot use dynamic formulas.
- Auto modifiers scale with a game value. Use `potential_trigger` for full trigger support.
- Use a unique prefix: `zz_mymod_`.
- Test in a throwaway campaign. A value change is not verified until it is observed.

## Sample files

| File | Shows |
| --- | --- |
| `balance/examples/zz_mymod_values.txt` | Named values, formulas, conditionals, iterators, AI weights |
| `balance/examples/zz_mymod_static_modifiers.txt` | Static modifier with category and effects |
| `balance/examples/zz_mymod_auto_modifiers.txt` | Auto modifier scaling with war exhaustion |
| `balance/examples/zz_mymod_defines.txt` | Single-value define overrides |
| `balance/examples/zz_mymod_l_english.yml` | Modifier localization keys |

## Grounding

- https://eu5wiki.org/script-values/
- https://eu5wiki.org/defines/
- https://eu5wiki.org/effects/
- https://eu5.paradoxwikis.com/Script_value
- https://eu5.paradoxwikis.com/Defines
- https://eu5.paradoxwikis.com/Modifier_modding
- https://eu5.paradoxwikis.com/Action_modding

## Orientation

v1.4.10 has 1,296 script values (https://eu5wiki.org/script-values/) and 73 define groups (https://eu5wiki.org/defines/). Confirm against script_docs for the target patch.
