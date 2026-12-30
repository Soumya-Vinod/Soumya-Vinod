"""The colours of every picture."""


def mix(a, b, t):
    """Colour t of the way from a to b."""
    p = [(int(a[i:i+2], 16), int(b[i:i+2], 16)) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in p)


def light(c):
    """How bright a colour looks, 0 to 1."""
    return sum(int(c[i:i+2], 16) * k for i, k in ((1, .3), (3, .59), (5, .11))) / 255


BACK = "#111915"    # behind everything
PANEL = "#18231d"   # raised areas
LINE = "#3b4f43"    # rules and outlines
QUIET = "#9db0a2"   # secondary text
TEXT = "#e9e7db"    # main text
GOLD = "#c0a468"    # the one highlight
ALERT = "#c47f62"   # something was caught or refused
SOFT = mix(QUIET, TEXT, .5)
DEEP = mix(BACK, "#000000", .35)
WOOD = "#231d16"
STEPS = [PANEL, "#2c4a39", "#48735a", "#7ba488", "#cfe3cf"]   # contribution squares, quiet to busy
BOOKS = ["#22402f", "#33523f", "#1b3430", "#4c5f45", "#c8bfa2", "#2a3b33", "#54432f", "#3d5a50"]
