# UI Checklist

Patch: EU5 1.4.10 (build 27086590).

## Before writing

- [ ] The target patch is confirmed. Default is 1.4.10.
- [ ] The request is mapped to localization, custom localization, GUI, tooltips, or data functions.
- [ ] Every GUI function used is confirmed on the GUI script page or in `script_docs`.
- [ ] Every trigger used in custom localization is valid in the declared `type` scope.
- [ ] Every localization key has a unique `zz_mymod_` prefix.
- [ ] The GUI file path is under `in_game/gui/` or `main_menu/gui/`.
- [ ] The window name is unique and prefixed.
- [ ] The scripted widget mapping is planned.
- [ ] The window open/close variable is planned.
- [ ] The tooltip template is planned.
- [ ] The progress bar values are planned.
- [ ] The generic action or scripted GUI key is confirmed.

## Writing

- [ ] Localization files use UTF-8 with BOM.
- [ ] Localization filenames end with `_l_<language>.yml`.
- [ ] The first line is the language header, for example `l_english:`.
- [ ] Every key is quoted.
- [ ] Comments start with `#`.
- [ ] `$key$` reuse is correct.
- [ ] Formatting codes are closed with `#!`.
- [ ] Icon codes use the `@name!` form.
- [ ] Data functions use square brackets and dot chaining.
- [ ] Custom localization uses `type`, `random_valid`, `text`, `trigger`, `localization_key`, and `fallback`.
- [ ] Custom localization triggers match the declared `type`.
- [ ] Custom localization has a fallback entry.
- [ ] GUI files use templates and types where they reduce repetition.
- [ ] The window `visible` property is bound to the toggle variable.
- [ ] The close button overrides `close_onclick`.
- [ ] The scripted widget mapping file uses UTF-8 with BOM.
- [ ] The mapping path is relative to `in_game/`.
- [ ] The mapping window name matches the window `name`.
- [ ] Tooltips use `tooltipwidget = { using = template }`.
- [ ] Progress bars use `FixedPointToFloat(...)` for fixed-point values.
- [ ] Generic action buttons use `left_click_and_hold_action` with a confirmed action name.
- [ ] Scripted GUI buttons use `GetScriptedGui('name')` with `GuiScope.SetRoot(GetPlayer.MakeScope).End`.
- [ ] No unconfirmed GUI function is used.
- [ ] No em dash or en dash is used in pack text.

## After writing

- [ ] Every localization key referenced by script or GUI exists.
- [ ] Every custom localization `localization_key` exists.
- [ ] Every custom localization call uses a matching scope.
- [ ] Every modifier name and description key exists.
- [ ] Every event title, description, option, and tooltip key exists.
- [ ] The GUI file loads without a parse error.
- [ ] The window appears when the toggle variable is set.
- [ ] The close button closes the window.
- [ ] The tooltip shows the intended text.
- [ ] The progress bar shows the intended value.
- [ ] The generic action button runs the intended action.
- [ ] The scripted GUI button runs the intended effect.
- [ ] The text values refresh as expected. If not, check the update caveat.
- [ ] No error appears in `error.log`.
- [ ] The report follows the output contract in `SKILL.md`.
- [ ] The report does not claim an in-game test that did not happen.

## Debug mode

- [ ] Start with `-debug_mode`.
- [ ] Enable UI Bounds under 2D Tools.
- [ ] Use Alt + LeftMouseButton to cycle widgets.
- [ ] Use Alt + RightMouseButton to open the file.
- [ ] Check both `in_game/gui` and `main_menu/gui`.

## Stop conditions

Stop and report if:

- A GUI function is not confirmed.
- A custom localization scope cannot be confirmed.
- A tooltip template field is not confirmed.
- A progress bar value cannot be converted with a confirmed function.
- A scripted GUI field is not confirmed.
- The request requires copying a vanilla GUI file without a documented overwrite.
