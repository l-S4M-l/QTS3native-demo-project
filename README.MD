# QTS3native Demo - Trickline Cheats

This is a small demo project built with `QTS3native` that shows how to create a Skate 3 native-style menu on top of RPCS3, bind it to controller input, and patch live game memory from menu actions.

The demo includes:

- a menu button to replace varial tricks with other tricks
- a slider to control ollie height strength
- an option toggle to enable or disable the ollie height feature
- a controller event hook that toggles ollie height when the left stick is clicked
- a bind combo to open the menu using `Left Trigger + Right Stick Click`

## Features

### Remove Varials

The **Remove Varials** button scans RPCS3 memory for specific trick data and replaces:

- varial kickflip -> 360 flip
- varial heelflip -> laser flip
- nollie varial heelflip -> nollie laser flip
- nollie varial kickflip -> nollie 360 flip

This is done with AOB scanning and direct memory writes through the internal RPCS3 process handle.

### Ollie Height Toggle

The demo also includes an **Ollie Height** feature.

- **Ollie Height (LS)** slider controls the strength from `1` to `100`
- **Ollie Height Enabled** option enables or disables the feature
- clicking the **left stick** toggles the custom ollie height on and off

When enabled:
- the demo writes a custom float value into game memory
- clicking the left stick again restores the default value

## Requirements

- Python 3.10+
- Windows
- RPCS3 running
- Skate 3 running in RPCS3
- `QTS3native` installed
- permission to read and write process memory

## Install

```bash
pip install QTS3native