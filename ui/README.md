# UI Guide

Patch: EU5 1.4.10 (build 27086590).

This folder covers localization, custom localization, GUI windows, tooltips, and data functions.

## Routing

| Request | Read |
| --- | --- |
| Add or change text, tooltips, or event strings | `ui/localization.md` |
| Pick text based on a trigger | `ui/custom-localization.md` |
| Add a window, panel, button, or progress bar | `ui/gui-windows.md` |
| Use data functions, variables, or tooltip templates | `ui/gui-datacontext.md` |
| Check UI work before reporting | `ui/ui-checklist.md` |
| Copy a sample | `ui/examples/` |

## Core rules

- Localization files use UTF-8 with BOM and end with `_l_<language>.yml`.
- Localization keys must match their declared scope. R10.
- Custom localization `type` must match the scope of its triggers.
- GUI files live in `in_game/gui/` or `main_menu/gui/`.
- A new window needs a scripted widget mapping in `in_game/gui/scripted_widgets/`.
- Use `GetVariableSystem.Toggle('name')` to open and close a window.
- Use `tooltipwidget = { using = template }` for tooltips.
- Use `FixedPointToFloat(...)` for progress bar values.
- Do not trust a tooltip preview when iterators or `PREV` are involved. R11.
- Do not use an unconfirmed GUI function. Check the GUI script page or `script_docs`.

## Sample files

| File | Shows |
| --- | --- |
| `ui/examples/customizable_localization/zz_mymod_custom_loc.txt` | Country custom localization with fallback |
| `ui/examples/localization/english/zz_mymod_l_english.yml` | Localization keys, formatting, icon, data function |
| `ui/examples/gui-fragments.gui` | Template, type, window, toggle, close button, tooltip, progress bar, action button, scripted GUI button |
| `ui/examples/scripted_widgets/zz_mymod_windows.txt` | Window mapping |
| `ui/examples/scripted_guis/zz_mymod_scripted_guis.txt` | Scripted GUI definition |

## Grounding

- https://eu5.paradoxwikis.com/Localization
- https://eu5.paradoxwikis.com/Interface_modding_guide
- https://eu5.paradoxwikis.com/GUI_script
- https://eu5.paradoxwikis.com/Scripted_gui
- https://eu5wiki.org/custom-localization/

## Orientation

v1.4.10 has 484 custom localization keys (https://eu5wiki.org/custom-localization/). Confirm against script_docs for the target patch.
