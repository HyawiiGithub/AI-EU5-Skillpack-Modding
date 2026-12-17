# Grounding Report

Patch: EU5 1.4.10 (build 27086590).

This report lists the source pages used for each file, how the counts were verified, and every item that could not be confirmed. The pack does not invent API. Unconfirmed items are labeled in the files and repeated here.

---

## Count verification

The EU5 Wiki footer states: "Data from Europa Universalis V 1.4.10 (build 27086590), taken from the game files."

| Surface | Count | Source | Verification |
| --- | ---: | --- | --- |
| Triggers | 1,968 | https://eu5wiki.org/triggers/ | Page headline and rows data |
| Effects | 1,662 | https://eu5wiki.org/effects/ | Page headline and rows data |
| Scopes | 143 | https://eu5wiki.org/scopes/ | Page headline and rows data |
| On actions | 256 | https://eu5wiki.org/on-actions/ | Page headline and rows data |
| On actions fired from code | 177 | https://eu5wiki.org/on-actions/rows.json | Counted `fired from code = Yes` rows |
| On actions expected scope none/any | 174 | https://eu5wiki.org/on-actions/?expected-scope=none%2Fany | Counted rows |
| On actions expected scope Country | 77 | https://eu5wiki.org/on-actions/?expected-scope=Country | Counted rows |
| On actions expected scope Location | 3 | https://eu5wiki.org/on-actions/?expected-scope=Location | Counted rows |
| On actions expected scope Exploration | 1 | https://eu5wiki.org/on-actions/?expected-scope=Exploration | Counted rows |
| Event targets | 308 | https://eu5wiki.org/event-targets/ | Page headline and rows data |
| Scripted triggers | 1,077 | https://eu5wiki.org/scripted-triggers/ | Page headline and rows data |
| Script values | 1,296 | https://eu5wiki.org/script-values/ | Page headline and rows data |
| Custom localization keys | 484 | https://eu5wiki.org/custom-localization/ | Page headline and rows data |
| Scripted effects | 586 | https://eu5wiki.org/scripted-effects/ | Page headline and rows data |
| Defines groups | 73 | https://eu5wiki.org/defines/ | Page headline and rows data |

### On_action count correction

The brief listed 174 code-fired on_actions. The wiki data gives:

- 256 on_actions listed.
- 177 fired from code (`Yes`).
- 78 not fired from code (`No`).
- 1 documentation row in the data feed.
- 174 on_actions with expected scope `none/any`.
- 77 with expected scope `Country`.
- 3 with expected scope `Location`.
- 1 with expected scope `Exploration`.

The number 174 is the `none/any` scope count, not the code-fired count. The pack uses 177 for code-fired and 174 for `none/any`. The scope counts cover 255 playable entries because the data feed includes one documentation row.

Selected on_action detail pages were checked to confirm the mapping:

- `monthly_country_pulse`: Country, fired from code Yes.
- `on_tamil_rebel_death`: none/any, fired from code No.
- `earthquake_location_pulse`: Location, fired from code Yes.
- `on_exploration_monthly_pulse`: Exploration, fired from code Yes.

---

## Per-file sources

### README.md

- https://eu5wiki.org/triggers/
- https://eu5wiki.org/effects/
- https://eu5wiki.org/scopes/
- https://eu5wiki.org/on-actions/
- https://eu5wiki.org/on-actions/?expected-scope=none%2Fany
- https://eu5wiki.org/on-actions/?expected-scope=Country
- https://eu5wiki.org/on-actions/?expected-scope=Location
- https://eu5wiki.org/on-actions/?expected-scope=Exploration
- https://eu5wiki.org/event-targets/
- https://eu5wiki.org/scripted-triggers/
- https://eu5wiki.org/script-values/
- https://eu5wiki.org/custom-localization/
- https://eu5wiki.org/scripted-effects/
- https://eu5wiki.org/defines/
- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Mod_compatibility
- https://eu5.paradoxwikis.com/Localization

### SKILL.md

- https://eu5.paradoxwikis.com/Scope
- https://eu5.paradoxwikis.com/Action_modding
- https://eu5.paradoxwikis.com/On_actions
- https://eu5.paradoxwikis.com/Event_modding
- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/Mod_compatibility

### reference/scopes.md

- https://eu5wiki.org/scopes/
- https://eu5wiki.org/event-targets/
- https://eu5.paradoxwikis.com/Scope
- https://eu5.paradoxwikis.com/On_actions

### reference/triggers.md

- https://eu5wiki.org/triggers/
- https://eu5.paradoxwikis.com/Trigger
- https://eu5.paradoxwikis.com/Scope

### reference/effects.md

- https://eu5wiki.org/effects/
- https://eu5.paradoxwikis.com/Effect
- https://eu5.paradoxwikis.com/Scope
- https://eu5.paradoxwikis.com/Modifier_modding

### reference/on-actions.md

- https://eu5wiki.org/on-actions/
- https://eu5wiki.org/on-actions/?expected-scope=none%2Fany
- https://eu5wiki.org/on-actions/?expected-scope=Country
- https://eu5wiki.org/on-actions/?expected-scope=Location
- https://eu5wiki.org/on-actions/?expected-scope=Exploration
- https://eu5.paradoxwikis.com/On_actions

### reference/event-targets.md

- https://eu5wiki.org/event-targets/
- https://eu5.paradoxwikis.com/Scope

### reference/scripted.md

- https://eu5wiki.org/scripted-triggers/
- https://eu5wiki.org/scripted-effects/
- https://eu5.paradoxwikis.com/Macro
- https://eu5.paradoxwikis.com/Mod_compatibility

### reference/script-values.md

- https://eu5wiki.org/script-values/
- https://eu5.paradoxwikis.com/Script_value
- https://eu5.paradoxwikis.com/Macro

### reference/custom-localization.md

- https://eu5wiki.org/custom-localization/
- https://eu5.paradoxwikis.com/Localization

### reference/defines.md

- https://eu5wiki.org/defines/
- https://eu5.paradoxwikis.com/Defines

### reference/ai.md

- https://eu5.paradoxwikis.com/Action_modding
- https://eu5wiki.org/on-actions/
- https://eu5wiki.org/effects/

### reference/load-order.md

- https://eu5.paradoxwikis.com/Mod_compatibility
- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/On_actions
- https://eu5.paradoxwikis.com/Defines

### reference/events.md

- https://eu5.paradoxwikis.com/Event_modding
- https://eu5wiki.org/effects/
- https://eu5wiki.org/on-actions/
- https://eu5.paradoxwikis.com/Localization

### reference/modifiers.md

- https://eu5.paradoxwikis.com/Modifier_modding
- https://eu5wiki.org/effects/
- https://eu5wiki.org/defines/

### checklists/pre-flight.md

- All core reference files.
- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/Action_modding

### checklists/post-write.md

- All core reference files.
- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Mod_compatibility
- https://eu5.paradoxwikis.com/Localization

### checklists/debug.md

- https://eu5.paradoxwikis.com/Mod_compatibility
- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/Event_modding
- https://eu5.paradoxwikis.com/On_actions
- https://eu5.paradoxwikis.com/Action_modding

### templates/metadata.json

- https://eu5.paradoxwikis.com/Mod_structure

### templates/mod-layout/README.txt

- https://eu5.paradoxwikis.com/Mod_structure
- https://eu5.paradoxwikis.com/Mod_compatibility
- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/Macro

---

## Unconfirmed items and conflicts

These items are labeled in the pack and must be checked against `script_docs` for the target patch.

1. `add_country_modifier` and `add_location_modifier` field name. The 1.4.10 EU5 Wiki detail page shows `name =`. The Paradox Wiki shows `modifier =`. The pack uses `name =` in 1.4.10 examples and warns about the conflict.
2. `trigger_event_silently` form. The 1.4.10 detail page shows `trigger_event = { id = X }`. The pack uses `trigger_event_non_silently` in examples and marks the silent form as a conflict.
3. `add_casus_belli` key. The effect name is `add_casus_belli`, but the usage block shown on the wiki uses `casus_belli = { ... }`. Verify the key before use.
4. `omens_event` scope. The event type is listed, but its scope is not confirmed on the linked page.
5. `age_event` scope. The event type is listed, but its scope is not confirmed on the linked page.
6. Default event type when `type` is omitted. The pack says it is likely `country_event` and tells the agent to state the type explicitly.
7. `game_id` and `multiplayer_synchronized` metadata fields. They appear in some mods but are not documented on the linked wiki pages. The template omits them.
8. `ShowNamedValue` localization function form. The pack says to confirm the exact function form.
9. `Scope.ScriptValue('name')` function form. The pack says to confirm the exact function form for the target patch.
10. Auto modifier `limit` restrictions. The linked page describes empirical restrictions: basic inequalities work, while `=`, `AND`, `OR`, and `NOT` may not. Use `potential_trigger` for full trigger support. Verify for the target patch.
11. Script value folder name. The Paradox Wiki infobox shows `common/script_value` while the page text and EU5 Wiki show `common/script_values/`. The pack uses `common/script_values/` and tells the agent to confirm the load stage.
12. `ai_will_do` trigger syntax. The trigger exists in the 1.4.10 trigger list, but its exact syntax is not shown on the linked pages. Confirm in `script_docs`.
13. `trigger_localization` and `effect_localization` entry structure. The Macro page names the fields but does not show a full entry. Confirm the structure in `script_docs`.
14. `on_action` optional scope names. The examples use `scope:target` as a placeholder. Confirm the exact scope name on the on_action detail page.
15. `active_outbreak(<disease>)` parameter. The example uses `zz_mymod_plague` as a placeholder. Replace it with a disease key confirmed in `script_docs`.
16. `add_opinion` modifier key. The example uses `zz_mymod_grateful` as a placeholder. Replace it with a defined opinion modifier key.
17. `on_war_declared` expected scope. Not used in the pack because the scope was not confirmed in the selected rows.
18. `government_type` as a trigger. Not found on the linked trigger pages. The pack does not use it.
19. `tax_base` as a trigger. Not found on the linked trigger pages. The pack does not use it.
20. `is_at_war`, `religion`, `has_capital`. Not found at the checked trigger slugs. The pack does not use them.

---

## Grounding rules used

- Every named trigger, effect, scope, on_action, event target, or script value in the pack comes from the linked pages or is marked as a placeholder or unconfirmed.
- Counts come from the EU5 Wiki 1.4.10 pages and rows data.
- Load-order and mod-structure rules come from the Paradox Wiki pages linked above.
- Where the two wikis conflict, the pack states the conflict and does not silently pick one.
- Where a fact is not confirmed, the pack says "unconfirmed - verify against script_docs for the target patch".
