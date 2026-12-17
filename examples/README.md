# Examples

Patch: EU5 1.4.10 (build 27086590).

These examples are complete, prefixed patterns. They use confirmed API from the linked wiki pages. Where a field name or scope is unconfirmed, the example says so.

## How to use an example

1. Pick the example that matches the request.
2. Replace `zz_mymod_` with your mod prefix.
3. Replace `zz_mymod_events` with your event namespace.
4. Replace placeholder keys such as `zz_mymod_plague` or `zz_mymod_grateful` with keys confirmed in `script_docs`.
5. Run `checklists/pre-flight.md` before writing and `checklists/post-write.md` after writing.
6. Load the mod in a throwaway campaign and read `error.log`.

## Example index

| File | What it shows | Key surfaces |
| --- | --- | --- |
| `01-country-event.md` | Country event with trigger, immediate, options, after, localization | events, triggers, effects, localization |
| `02-on-action-chain.md` | Monthly on_action subscription that fires an event | on_actions, events, variables |
| `03-scripted-macros.md` | Scripted trigger and effect with arguments and inline macros | scripted triggers, scripted effects |
| `04-script-values.md` | Named values, formulas, conditionals, iterators, AI weights | script values |
| `05-action-ai.md` | Generic action with AI fields and localization | actions, AI, localization |
| `06-mission.md` | Mission with tasks, select trigger, and completion rewards | missions, triggers, effects |
| `07-situation.md` | Situation with monthly effects, map color, and event category | situations, events, GUI |
| `08-disaster.md` | Disaster with modifier, monthly effects, and end condition | disasters, modifiers, events |
| `09-modifier-and-localization.md` | Static modifier, auto modifier, and localization keys | modifiers, localization |

## Shared prefix

All examples use `zz_mymod_` as the script key prefix and `zz_mymod_events` as the event namespace. The file prefix range is `80_` to `89_` for files that need a numeric prefix.

## Shared rules

- Guard every `scope:x` that may be absent.
- Use `trigger_if` only in trigger blocks.
- Use `if` only in effect blocks.
- Put tuning numbers in script values.
- Use UTF-8 with BOM for script and localization files.
- Do not claim an in-game test unless it happened.

## Orientation

The examples use the v1.4.10 surfaces: 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions, 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
