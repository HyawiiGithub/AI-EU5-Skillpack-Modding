# Gameplay Guide

Patch: EU5 1.4.10 (build 27086590).

This folder covers events, on_actions, missions, situations, disasters, actions, and buildings.

## Routing

| Request | Read |
| --- | --- |
| Add or change an event | `gameplay/events.md` |
| Hook into a pulse or another on_action | `gameplay/on-actions-deep.md` |
| Add a mission or task tree | `gameplay/missions.md` |
| Add a situation | `gameplay/situations.md` |
| Add a disaster | `gameplay/disasters.md` |
| Add an action the AI can use | `gameplay/actions-ai.md` |
| Add a building | `gameplay/buildings.md` |

## Core rules

- Check the expected scope before subscribing to an on_action. R5.
- Guard every optional scope. R3.
- Use event targets for relationships. R6.
- Put tuning numbers in script values. R7.
- Use a unique prefix for every event namespace, on_action, mission, situation, disaster, action, and building.
- Do not replace base game files when an append or a prefixed object works.
- Confirm field names against `script_docs` when a wiki page is marked older than 1.4.10.

## Page verification status

| Page | Last verified on the wiki | Action |
| --- | --- | --- |
| Event modding | Current | Use as written, check conflicts |
| On actions | Current | Use as written |
| Action modding | Current | Use as written |
| Mission modding | 1.0 | Confirm fields in `script_docs` |
| Situation modding | Pre-release | Confirm fields in `script_docs` |
| Disaster modding | 1.0 | Confirm fields in `script_docs` |
| Building modding | Current | Use as written |

## Grounding

- https://eu5.paradoxwikis.com/Event_modding
- https://eu5.paradoxwikis.com/On_actions
- https://eu5.paradoxwikis.com/Action_modding
- https://eu5.paradoxwikis.com/Mission_modding
- https://eu5.paradoxwikis.com/Situation_modding
- https://eu5.paradoxwikis.com/Disaster_modding
- https://eu5.paradoxwikis.com/Building_modding
- https://eu5wiki.org/on-actions/
- https://eu5wiki.org/effects/
- https://eu5wiki.org/triggers/

## Orientation

v1.4.10 has 256 on_actions (177 fired from code), 1,968 triggers, 1,662 effects, and 308 event targets. Confirm against script_docs for the target patch.
