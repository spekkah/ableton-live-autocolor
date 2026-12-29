# Ableton AutoColor

Automatically assign track colors in Ableton Live based on track names.

ColorChanger is a MIDI Remote Script that automatically colors MIDI tracks, audio tracks, group tracks, and return tracks according to configurable keyword rules.

## Features

- Automatic track coloring based on track names.
- Case-insensitive keyword matching.
- Separate color rules for macro groups, groups, utility tracks, sends, and individual tracks.
- Support for nested group tracks.
- Support for return tracks.
- Automatic color assignment when loading a Live Set.
- Configurable themes and keyword mappings.
- Automatic detection of track renaming.

## Color Palette

The script uses Ableton Live's 70 color slots (indices 0–69),
which are customized by the required Catppuccin Macchiato palette patch.

![Ableton Live Color Palette](assets/palette.svg)

## Prerequisites

**Important: The Catppuccin Macchiato palette patch is required.**

ColorChanger relies on Ableton Live's built-in color indices (0–69). It does not modify the palette itself.

Before installing ColorChanger, you must apply the following patch to Ableton Live:

[Catppuccin Macchiato for Ableton Live 12](https://github.com/spekkah/ableton-live-catppuccin-macchiato)

The patch replaces Ableton Live's default 70 color slots with the Catppuccin Macchiato palette. Without it, ColorChanger will still assign color indices, but the resulting colors will be Ableton's default colors rather than Catppuccin Macchiato.

**Installation order:**

1. Back up your Ableton Live application.
2. Follow the installation instructions in the palette patch repository.
3. Install ColorChanger following the instructions below.

**Platform requirements:** The palette patch modifies the ARM64 executable. On Apple Silicon, Ableton Live must run natively, not through Rosetta. See the patch repository for additional requirements.

## Installation

1. Locate your Ableton Live User Library.
2. Open or create the `Remote Scripts` folder.
3. Create a folder named `ColorChanger`.
4. Copy the repository contents into that folder, preserving the directory structure.
5. Restart Ableton Live.
6. Open **Preferences → Link, Tempo & MIDI**.
7. Under Control Surface, select `ColorChanger`.
8. Set Input and Output to `None`.

The resulting directory structure should look like this:

```text
Remote Scripts/
└── ColorChanger/
    ├── __init__.py
    ├── ColorChanger.py
    ├── config.py
    ├── themes/
    │   └── macchiato.py
    └── assets/
        └── palette.svg
```

## Configuration

### Selecting a Theme

Edit `config.py`:

```python
THEME = "themes/macchiato.py"
```

You can create additional themes inside the `themes` directory and select them through this configuration file.

### Customizing Colors

Each theme contains separate mappings for different track categories:

| Section       | Purpose                               |
| ------------- | ------------------------------------- |
| `MACROGROUPS` | Top-level groups and premaster        |
| `GROUPS`      | Group tracks                          |
| `UTILITY`     | Sidechain, triggers, references, etc. |
| `SENDS`       | Return and send-related tracks        |
| `SINGLES`     | Individual instruments and tracks     |

Assign keywords to colors using the `Color` enum.

For example:

```python
SINGLES = {
    "kick": Color.RED,
    "bass": Color.BLUE,
    "snare": Color.PEACH,
}
```

### Color Rows

The theme uses different palette rows to visually distinguish track categories.

Color indices range from `0` to `69`. The row offsets are defined in the theme file.

### Applying Colors on Load

```python
APPLY_ON_LOAD = True
```

Set this to `False` to skip automatic coloring of existing tracks
when ColorChanger initializes. Newly added or renamed tracks
will still be colored automatically.

## Usage

Rename a track using a keyword defined in the active theme.

Color matching is case-insensitive. When a matching keyword is found, the corresponding color is assigned automatically.

## Compatibility and Testing

Tested on:

- macOS 27.3.1
- Ableton Live 12.2.1 Suite

Other operating systems and Ableton Live versions have not been tested.

**Patch compatibility:** The patch currently targets the Ableton Live 12.2.1 Suite
ARM64 executable. Other Live builds may not be supported.

The default installation path in `patch.sh` is:
`/Applications/Ableton Live 12 Suite.app`.

Update `LIVE_APP` in the palette patch repository's `patch.sh`
if your installation is located elsewhere.

## License

MIT License. See [LICENSE](LICENSE) for details.
