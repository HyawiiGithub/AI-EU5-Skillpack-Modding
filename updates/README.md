# Patch Updates

Patch: EU5 1.4.10 (build 27086590).

This folder tracks the game patch baseline, the update procedure, count verification, changelog, and versioning.

## Routing

| Request | Read |
| --- | --- |
| "What is the current baseline?" | `updates/1.4.10-baseline.md` |
| "The game updated. What do I change?" | `updates/patch-update-protocol.md` |
| "Are these counts still right?" | `updates/count-verification.md` |
| "Write a changelog entry" | `updates/changelog-template.md` |
| "How should the pack be versioned?" | `updates/versioning.md` |
| "Run the count tool" | `tools/count_surfaces.py` |
| "Update the vanilla indexes" | `tools/build_vanilla_indexes.py` |

## Current baseline

- Game patch: 1.4.10
- Build: 27086590
- Pack revision: 1.4.10-r1
- Counts: see `updates/1.4.10-baseline.md`

## Update rule

Do not carry a count or an API name from an old patch into a new patch without checking it. Every reference file ends with an Orientation line that states the v1.4.10 count and reminds the agent to confirm against `script_docs` for the target patch.

## Grounding

- https://eu5wiki.org/triggers/
- https://eu5wiki.org/effects/
- https://eu5wiki.org/scopes/
- https://eu5wiki.org/on-actions/
- https://eu5wiki.org/event-targets/
- https://eu5wiki.org/scripted-triggers/
- https://eu5wiki.org/script-values/
- https://eu5wiki.org/custom-localization/
- https://eu5wiki.org/scripted-effects/
- https://eu5wiki.org/defines/

## Orientation

v1.4.10 has 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions, 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
