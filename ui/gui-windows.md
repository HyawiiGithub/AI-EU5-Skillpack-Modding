# GUI Windows

Patch: EU5 1.4.10 (build 27086590).

## File locations

- GUI files live in `in_game/gui/` or `main_menu/gui/`.
- A new window needs a scripted widget mapping in `in_game/gui/scripted_widgets/`.
- Scripted GUI definitions live in `in_game/common/scripted_guis/`.
- GUI files use UTF-8 with BOM where required.

## Templates

Templates are containers for properties. `using = template_name` adds the template's properties to the current widget or container.

```paradox
template zz_mymod_tooltip_template {
    ContextualTooltipType = {
        blockoverride "title_text" {
            text = "zz_mymod_window_title"
        }
    }
}
```

## Types

Types are reusable widgets or containers. Reference a type by name inside a widget.

```paradox
types zz_mymod_types {
    type zz_mymod_button = button_default {
        size = { 120 32 }
        text = "zz_mymod_button_confirm"
        onclick = "[GetVariableSystem.Toggle('zz_mymod_window_open')]"
        tooltipwidget = {
            using = zz_mymod_tooltip_template
        }
    }
}
```

```paradox
widget = {
    zz_mymod_button = {}
}
```

## Windows

A window is a top-level entity. Every visible interface element is inside a window.

```paradox
window = {
    name = "zz_mymod_window"
    parentanchor = center
    size = { 100% 100% }
    alwaystransparent = yes
    visible = "[GetVariableSystem.Exists('zz_mymod_window_open')]"

    vbox = {
        parentanchor = center
        size = { 420 260 }
        margin = { 10 10 }

        text_single = {
            name = "zz_mymod_title"
            text = "zz_mymod_window_title"
        }

        zz_mymod_button = {}
    }
}
```

## Scripted widgets

Create `in_game/gui/scripted_widgets/zz_mymod_windows.txt` and map the GUI file to the window:

```text
gui/zz_mymod_windows.gui = zz_mymod_window
```

Rules:

- The file must use UTF-8 with BOM.
- The left side is the path from `in_game/`.
- The right side is the window name.
- Without this mapping, the window does not appear unless it is opened with a console command.
- The wiki shows spaces around `=` in the mapping. Verify the exact syntax in `script_docs` if the mapping does not load.

## Opening and closing

Use a variable toggle. Bind the window `visible` property to the variable and toggle it from a button.

```paradox
visible = "[GetVariableSystem.Exists('zz_mymod_window_open')]"
```

```paradox
onclick = "[GetVariableSystem.Toggle('zz_mymod_window_open')]"
```

Console alternative:

```paradox
onclick = "[ExecuteConsoleCommand('GUI.CreateWidget gui/zz_mymod_windows.gui zz_mymod_window')]"
```

```paradox
onclick = "[ExecuteConsoleCommand('GUI.ClearWidgets zz_mymod_window')]"
```

## Close button

```paradox
widget = {
    parentanchor = right
    position = { 0 130 }
    size = { 40 40 }

    ui_direction_button_holder_right = {}

    button_close_alt = {
        blockoverride "close_onclick" {
            onclick = "[GetVariableSystem.Toggle('zz_mymod_window_open')]"
        }
    }
}
```

## Tooltips

```paradox
tooltipwidget = {
    using = zz_mymod_tooltip_template
}
```

```paradox
tooltipwidget = {
    using = zz_mymod_tooltip_template
    blockoverride "tooltip_content" {
        using = action_tooltip_inner_content
    }
}
```

## Progress bar

```paradox
progressbar = {
    size = { 400 14 }
    using = progress_bar_blue_grey_alt
    min = 0
    max = "[FixedPointToFloat(Country.MakeScope.Var('zz_mymod_progress_max').GetValue)]"
    value = "[FixedPointToFloat(Country.MakeScope.Var('zz_mymod_progress').GetValue)]"
    noprogresstexture = "gfx/interface/progressbars/progress_gray_bg.dds"
    block "progress_setup" {}
    tooltipwidget = {
        using = zz_mymod_tooltip_template
    }
}
```

Rules:

- `min` can be a number or a script value.
- `max` and `value` use `FixedPointToFloat(...)` for fixed-point values.
- Progress bars update on the monthly tick. Text values may not refresh until an event is clicked. See the update caveat below.

## Generic action button

```paradox
card_header_action_button_04 = {
    size = { 80 40 }
    actor = "[Player]"
    parameter = {
        parameter_name = "target"
        parameter_value = "[Country]"
    }
    left_click_and_hold_action = {
        action_name = "zz_mymod_fund_army_action"
    }
    tooltipwidget = {
        using = zz_mymod_tooltip_template
    }
}
```

Rules:

- `actor` is the country that clicks the button.
- `parameter` passes the target.
- `left_click_and_hold_action` names the generic action.
- The action must exist in `in_game/common/generic_actions/`.

## Scripted GUI button

Scripted GUI definitions connect triggers and effects to GUI elements.

```paradox
zz_mymod_scripted_gui = {
    scope = country
    is_shown = {
        is_ai = no
    }
    is_valid = {
        gold >= zz_mymod_treasury_threshold
    }
    effect = {
        add_prestige = 5
    }
    ai_is_valid = {
        always = no
    }
    ai_chance = 0
    ai_frequency = 12
}
```

```paradox
button = {
    using = default_button
    size = { 100% 100% }
    text = "zz_mymod_button_confirm"
    onclick = "[GetScriptedGui('zz_mymod_scripted_gui').Execute(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
    visible = "[GetScriptedGui('zz_mymod_scripted_gui').IsShown(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
    enabled = "[GetScriptedGui('zz_mymod_scripted_gui').IsValid(GuiScope.SetRoot(GetPlayer.MakeScope).End)]"
    tooltip = "zz_mymod_button_tooltip"
}
```

Rules:

- `scope` is the scope type for the scripted GUI.
- `is_shown` controls visibility. `is_valid` controls whether it can be clicked.
- `effect` runs on click.
- `ai_is_valid`, `ai_chance`, and `ai_frequency` control AI use.
- Confirm the exact scripted GUI fields in `script_docs` for the target patch.

## Debugging

- Start the game with `-debug_mode`.
- Open the debug console and enable **UI Bounds** under 2D Tools.
- Use Alt + LeftMouseButton to cycle through GUI widgets.
- Alt + RightMouseButton opens the file, usually in Notepad by default.
- GUI files can be in `in_game/gui` or `main_menu/gui`. UI Bounds does not show which one.

## Update caveat

A scripted variable shown as text may not update when its calculation changes. In some cases the GUI updates only when an event is clicked. A calculation done in an on_action or an invisible event gives the correct value, but the text may not refresh. Progress bars update on the monthly tick. Test the display in game.

## Anti-patterns

- Creating a window without a scripted widget mapping.
- Using a window name that does not match the mapping.
- Forgetting UTF-8 BOM on the scripted widget file.
- Using `GetVariableSystem.Toggle` on a variable that is not bound to `visible`.
- Using an unconfirmed GUI function.
- Putting a progress bar value in a raw fixed-point variable without `FixedPointToFloat`.
- Expecting a text value to refresh immediately after an on_action calculation.
- Using an em dash or en dash in pack text. Use a hyphen or a colon.

Orientation: GUI is not a counted wiki surface. The v1.4.10 pack covers 484 custom localization keys and 256 on_actions that GUI scripts interact with. Confirm against script_docs for the target patch.
