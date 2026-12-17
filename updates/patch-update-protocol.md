# Patch Update Protocol

Patch: EU5 1.4.10 (build 27086590).

Use this protocol when the game updates. Do not carry old counts or old API names into a new patch without checking them.

## Step 1: Record the new patch

- [ ] Read the official patch notes.
- [ ] Record the new game version and build number.
- [ ] Record the release date.
- [ ] Create a new baseline file in `updates/`, for example `updates/1.5.0-baseline.md`.
- [ ] Copy the old baseline and mark every count as "to verify".

## Step 2: Check the wiki data

- [ ] Open each linked EU5 Wiki page and record the new count.
- [ ] Run `tools/count_surfaces.py` and compare the output with the page headlines.
- [ ] Check the on_action expected-scope views.
- [ ] Check the on_action fired-from-code count.
- [ ] Record any page that has not been updated to the new patch.
- [ ] Do not use a count from an old patch if the page footer still shows the old build.

## Step 3: Check script_docs

- [ ] Open `script_docs` for the new patch.
- [ ] Check every trigger, effect, scope, on_action, event target, script value, and custom localization key used in the pack.
- [ ] Check every field name conflict listed in `updates/1.4.10-baseline.md`.
- [ ] Check every unconfirmed item listed in `grounding-report.md`.
- [ ] Record any API that was removed, renamed, or changed.
- [ ] Record any new API that the pack should cover.

## Step 4: Update the core pack

- [ ] Update the patch header in every reference file.
- [ ] Update the counts in `README.md`, `grounding-report.md`, and every Orientation line.
- [ ] Update `reference/on-actions.md` scope groups and selected on_actions.
- [ ] Update `reference/event-targets.md` examples.
- [ ] Update `reference/script-values.md` examples.
- [ ] Update `reference/defines.md` examples.
- [ ] Update `reference/custom-localization.md` examples.
- [ ] Update `reference/ai.md` if the AI fields changed.
- [ ] Update `reference/load-order.md` if load rules changed.
- [ ] Update `reference/events.md` and `reference/modifiers.md` if fields changed.
- [ ] Update `checklists/pre-flight.md`, `checklists/post-write.md`, and `checklists/debug.md` if the workflow changed.
- [ ] Update `templates/metadata.json` if metadata fields changed.

## Step 5: Update the topic branches

- [ ] `examples`: update every example to the new patch.
- [ ] `ui`: update localization, custom localization, GUI, and data function examples.
- [ ] `balance`: update script value, define, and modifier examples.
- [ ] `gameplay`: update events, on_actions, missions, situations, disasters, actions, and buildings.
- [ ] `starter`: update the starter mod files and metadata.
- [ ] `patches`: update the baseline, changelog, and count tool.
- [ ] `vanilla`: copy the new game files and run `tools/build_vanilla_indexes.py` to refresh `VANILLA-INDEX.md`, `VANILLA-EVENTS-INDEX.md`, and `VANILLA-GUI-INDEX.md`.

## Step 6: Update the changelog

- [ ] Add a new entry to `updates/changelog-template.md` or a new changelog file.
- [ ] List every changed count.
- [ ] List every changed API.
- [ ] List every new unconfirmed item.
- [ ] List every resolved conflict.

## Step 7: Test

- [ ] Load the starter mod in a throwaway campaign.
- [ ] Load at least one example from each topic branch.
- [ ] Read `error.log` after each load.
- [ ] Record what was tested and what was not tested.
- [ ] Do not claim a test that did not happen.

## Step 8: Version and commit

- [ ] Set the pack revision in `updates/versioning.md`.
- [ ] Commit with the author `HyawiiGithub`.
- [ ] Do not add a co-author line.
- [ ] Do not push until the user asks.

## Rules

- Do not silently carry a count from an old patch.
- Do not silently keep an API name that `script_docs` no longer lists.
- Do not mark a page as updated if its footer still shows the old build.
- Do not claim a test that did not happen.
- If a page is not updated, state the gap and tell the agent to verify against `script_docs`.

## Orientation

This protocol starts from the v1.4.10 baseline: 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions (177 fired from code), 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
