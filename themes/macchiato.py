from enum import IntEnum


class Color(IntEnum):
    RED = 0
    MAROON = 1
    PEACH = 2
    YELLOW = 3
    LIME = 4
    GREEN = 5
    TEAL = 6
    SKY = 7
    SAPPHIRE = 8
    BLUE = 9
    LAVENDER = 10
    MAUVE = 11
    PINK = 12
    NEUTRAL = 13


SHIFT_1 = 14  # Row 2: tracks (default)
SHIFT_2 = 28  # Row 3: small groups
SHIFT_3 = 42  # Row 4: macrogroups / premaster
SHIFT_4 = 56  # Row 5: utility / triggers

APPLY_ON_LOAD = True

MACROGROUPS = {
    "grp groove": Color.RED,
    "grp rhythm": Color.RED,
    "grp music": Color.GREEN,
    "grp mix": Color.NEUTRAL,
    "premaster": Color.NEUTRAL,
    "master": Color.NEUTRAL,
    "main": Color.NEUTRAL,
}

GROUPS = {
    "grp lows": Color.BLUE,
    "grp drums": Color.RED,
    "grp snares": Color.PEACH,
    "grp hats": Color.YELLOW,
    "grp cymbals": Color.YELLOW,
    "grp tops": Color.LIME,
    "grp percussion": Color.MAROON,
    "grp perc": Color.MAROON,
    "grp breaks": Color.LIME,
    "grp guitars": Color.GREEN,
    "grp strings": Color.GREEN,
    "grp brass": Color.GREEN,
    "grp keys": Color.TEAL,
    "grp pads": Color.TEAL,
    "grp arps": Color.LAVENDER,
    "grp synths": Color.MAUVE,
    "grp leads": Color.MAUVE,
    "grp vocals": Color.PINK,
    "grp fx": Color.SKY,
}

UTILITY = {
    "sidechain": Color.NEUTRAL,
    "trigger": Color.NEUTRAL,
    "ghost": Color.NEUTRAL,
    "ref": Color.NEUTRAL,
    "sc": Color.NEUTRAL,
    "system": Color.NEUTRAL,
}

SENDS = {
    "reverb": Color.SKY,
    "delay": Color.SKY,
    "send": Color.SKY,
}

SINGLES = {
    "bass": Color.BLUE,
    "sub": Color.BLUE,
    "kick": Color.RED,
    "snare": Color.PEACH,
    "clap": Color.PEACH,
    "rimshot": Color.PEACH,
    "rim": Color.PEACH,
    "open hat": Color.YELLOW,
    "hat": Color.YELLOW,
    "cymbals": Color.YELLOW,
    "cymbal": Color.YELLOW,
    "ride": Color.YELLOW,
    "crash": Color.YELLOW,
    "breaks": Color.LIME,
    "break": Color.LIME,
    "shakers": Color.LIME,
    "shaker": Color.LIME,
    "tambourine": Color.LIME,
    "tamb": Color.LIME,
    "percussion": Color.MAROON,
    "perc": Color.MAROON,
    "foley": Color.MAROON,
    "guitar": Color.GREEN,
    "strings": Color.GREEN,
    "brass": Color.GREEN,
    "rhodes": Color.TEAL,
    "piano": Color.TEAL,
    "organ": Color.TEAL,
    "keys": Color.TEAL,
    "pads": Color.TEAL,
    "pad": Color.TEAL,
    "vocals": Color.PINK,
    "vocal": Color.PINK,
    "vox": Color.PINK,
    "synth": Color.MAUVE,
    "lead": Color.MAUVE,
    "arp": Color.LAVENDER,
    "riser": Color.SKY,
    "impact": Color.SKY,
    "fx": Color.SKY,
}


def export_colors():
    sources = [
        ("MACROGROUPS", MACROGROUPS, SHIFT_3),
        ("GROUPS", GROUPS, SHIFT_2),
        ("UTILITY", UTILITY, SHIFT_4),
        ("SENDS", SENDS, 0),
        ("SINGLES", SINGLES, SHIFT_1),
    ]

    return {
        section: {key: int(color) + shift for key, color in mapping.items()}
        for section, mapping, shift in sources
    }
