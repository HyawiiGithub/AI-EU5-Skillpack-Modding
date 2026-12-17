# Changelog Template

Patch: EU5 1.4.10 (build 27086590).

## Template

```text
## <pack revision> - <game patch> (build <build>)

Date: <YYYY-MM-DD>
Author: HyawiiGithub

### Counts

- Triggers: <old> -> <new>
- Effects: <old> -> <new>
- Scopes: <old> -> <new>
- On actions: <old> -> <new>
- On actions fired from code: <old> -> <new>
- Event targets: <old> -> <new>
- Scripted triggers: <old> -> <new>
- Script values: <old> -> <new>
- Custom localization keys: <old> -> <new>
- Scripted effects: <old> -> <new>
- Defines groups: <old> -> <new>

### API changes

- <removed, renamed, or changed API>
- <new API covered>

### Conflicts resolved

- <conflict and resolution>

### New unconfirmed items

- <item and the script_docs check needed>

### Files changed

- <path>
- <path>

### Tested

- <what was loaded and what was observed>
- <what was not tested>
```

## Example entry

```text
## 1.4.10-r1 - 1.4.10 (build 27086590)

Date: 2026-12-17
Author: HyawiiGithub

### Counts

- Triggers: 1,968
- Effects: 1,662
- Scopes: 143
- On actions: 256
- On actions fired from code: 177
- Event targets: 308
- Scripted triggers: 1,077
- Script values: 1,296
- Custom localization keys: 484
- Scripted effects: 586
- Defines groups: 73

### API changes

- Initial pack for 1.4.10.

### Conflicts resolved

- None. Conflicts are documented in updates/1.4.10-baseline.md.

### New unconfirmed items

- add_country_modifier and add_location_modifier field name: name = on the 1.4.10 EU5 Wiki, modifier = on the Paradox Wiki.
- trigger_event_silently form: trigger_event = { id = X } on the 1.4.10 detail page.
- Event category values: situation_event and disaster_event on the Event modding page, situation and disaster on the Situation and Disaster pages.
- omen_event and age_event scopes.
- game_id and multiplayer_synchronized metadata fields.

### Files changed

- Initial commit.

### Tested

- Static review only. The starter mod was not loaded in game by the pack author.
```

## Rules

- Use the author `HyawiiGithub`.
- Do not add a co-author line.
- Do not claim a test that did not happen.
- List every count change.
- List every API change.
- List every new unconfirmed item.
- Keep the entry short and factual.

## Orientation

This changelog starts from the v1.4.10 baseline: 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions (177 fired from code), 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
