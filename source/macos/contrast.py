"""WCAG 2.x contrast helpers. No dependencies."""
import re

HEX = re.compile(r"^#[0-9a-f]{6}([0-9a-f]{2})?$")


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def over(fg, bg):
    """Flatten an #rrggbbaa colour onto an opaque background."""
    a = int(fg[7:9], 16) / 255 if len(fg) == 9 else 1
    return "#" + "".join(f"{round(f * a + b * (1 - a)):02x}" for f, b in zip(rgb(fg), rgb(bg)))


def lum(h):
    c = [v / 255 for v in rgb(h)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(fg, bg):
    a, b = lum(over(fg, bg)), lum(bg)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)
