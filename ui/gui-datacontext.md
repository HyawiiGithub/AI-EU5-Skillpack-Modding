# GUI Data Context and Functions

Patch: EU5 1.4.10 (build 27086590).

## Dot chaining

Within square brackets, functions and promotes chain with dots.

```text
[State.GetJobseekersDesc]
[GetPopTypeByName('peasants').GetName]
```

Functions and promotes that take arguments use parentheses immediately after the name.

## Scope context

Common scope roots in GUI:

- `Country`: the player's country in many panels.
- `Player`: the player country in action buttons.
- `GetPlayer`: the player object. Use `GetPlayer.MakeScope` to get its scope.
- `Scope`: a generic scope.
- `GuiScope`: a top scope used by scripted GUI functions.
- `ROOT`: the root scope of the current context.

Examples:

```text
[Country.MakeScope.GetVariable('zz_mymod_researcher').GetCharacter]
[GetPlayer.MakeScope]
[ROOT.GetCountry.Custom('zz_mymod_ruler_residence')]
```

## Common functions

| Function | Use |
| --- | --- |
| `GetVariableSystem.Exists('name')` | True if a GUI variable exists. |
| `GetVariableSystem.Toggle('name')` | Toggle a GUI variable. |
| `Country.MakeScope.Var('name').GetValue` | Read a variable value. |
| `Country.MakeScope.GetVariable('name').GetCharacter` | Read a character from a variable. |
| `FixedPointToFloat(...)` | Convert a fixed-point value for display. |
| `GetScriptedGui('name').Execute(GuiScope.SetRoot(GetPlayer.MakeScope).End)` | Run a scripted GUI effect. |
| `GetScriptedGui('name').IsShown(GuiScope.SetRoot(GetPlayer.MakeScope).End)` | Check scripted GUI visibility. |
| `GetScriptedGui('name').IsValid(GuiScope.SetRoot(GetPlayer.MakeScope).End)` | Check scripted GUI validity. |
| `Scope.ScriptValue('name')` | Show a script value. Confirm the exact form. |
| `ShowModifier('name')` | Show a modifier tooltip. Confirm the exact form. |
| `ShowAutoModifierEffect('name')` | Show an auto modifier tooltip. Confirm the exact form. |
| `Custom('name')` | Call a custom localization. |

## Examples

```paradox
# Window visibility from a GUI variable.
visible = "[GetVariableSystem.Exists('zz_mymod_window_open')]"

# Toggle a GUI variable.
onclick = "[GetVariableSystem.Toggle('zz_mymod_window_open')]"

# Character portrait data context from a country variable.
datacontext = "[Country.MakeScope.GetVariable('zz_mymod_researcher').GetCharacter]"

# Progress bar values from country variables.
max = "[FixedPointToFloat(Country.MakeScope.Var('zz_mymod_progress_max').GetValue)]"
value = "[FixedPointToFloat(Country.MakeScope.Var('zz_mymod_progress').GetValue)]"

# Scripted GUI button.
onclick = "[GetScriptedGui('zz_mymod_scripted_gui').Execute(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
visible = "[GetScriptedGui('zz_mymod_scripted_gui').IsShown(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
enabled = "[GetScriptedGui('zz_mymod_scripted_gui').IsValid(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
```

## Tooltip templates

```paradox
template zz_mymod_tooltip_template {
    ContextualTooltipType = {
        blockoverride "title_icon" {
            icon = {
                using = tooltip_title_icon_size
                texture = "gfx/interface/icons/zz_mymod_icon.dds"
            }
        }
        blockoverride "title_text" {
            text = "zz_mymod_window_title"
        }
        blockoverride "concept_link" {
            text = "[zz_mymod_concept|e]"
        }
    }
}
```

Rules:

- Use `tooltipwidget = { using = template }` to attach a tooltip.
- Use `blockoverride` to change one part of a vanilla template.
- Not every tooltip type exposes every field. Test the tooltip in game.
- The `[zz_mymod_concept|e]` form is a concept link. Confirm the concept key exists.

## Data types

The GUI script page lists data types such as `Country`, `Character`, `Location`, `Province`, `Market`, `Situation`, `Disaster`, `MissionDefinition`, `ScriptedGui`, `CFixedPoint`, and `TopScope`. Use the type that matches the scope you are in.

## Update caveat

A scripted variable shown as text may not update when its calculation changes. In some cases the GUI updates only when an event is clicked. A calculation done in an on_action or an invisible event gives the correct value, but the text may not refresh. Progress bars update on the monthly tick. Test the display in game.

## Anti-patterns

- Using a function that is not on the GUI script page or in `script_docs`.
- Calling `Country` functions from a non-Country scope.
- Forgetting `FixedPointToFloat` on a fixed-point value.
- Using `GetVariableSystem.Toggle` on a variable that is not bound to `visible`.
- Expecting a text value to refresh immediately after an on_action calculation.
- Trusting a tooltip preview when iterators or `PREV` are involved. R11.
- Using an em dash or en dash in pack text. Use a hyphen or a colon.

Orientation: GUI data functions are not a counted wiki surface. The v1.4.10 pack covers 484 custom localization keys and 256 on_actions that GUI scripts interact with. Confirm against script_docs for the target patch.
