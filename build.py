#!/usr/bin/env python3
"""Fill src/style.json with each accent from palette.json, and write the Zed theme family."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent

# Backgrounds that code can sit on, and the least WCAG contrast every kind of token must keep there.
BACKGROUNDS = {
    "editor.background": 4.5,
    "editor.active_line.background": 4.5,
    "version_control.word_added": 4,
    "version_control.word_deleted": 4,
    "search.match_background": 4,
    "search.active_match_background": 3.5,
}


def blend(hex_color, page):
    """The color seen when a hex, possibly with transparency, lies over the page."""
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in range(1, len(hex_color), 2)]
    alpha = channels.pop() if len(channels) == 4 else 1
    return [c * alpha + p * (1 - alpha) for c, p in zip(channels, page)]


def contrast(a, b):
    def luminance(rgb):
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def check(name, text, background, least, page="#000000"):
    page = blend(page, [0, 0, 0])
    ratio = contrast(blend(text, page), blend(background, page))
    if ratio < least:
        raise SystemExit(f"{name} is only {ratio:.2f}:1, below {least}")


def variants():
    """Every accent in light and dark: its name, accent, mode and colors."""
    palette = json.loads((ROOT / "palette.json").read_text())
    roles = json.loads((ROOT / "src/roles.json").read_text())
    for accent, modes in palette["accent"].items():
        for mode, shades in modes.items():
            colors = {f"gray-{step}": color["hex"] for step, color in palette["gray"].items()}
            colors |= {name: color["hex"] for name, color in shades.items()}
            colors |= {name: color[mode]["hex"] for name, color in palette["signal"].items()}
            colors["highlight"] = palette["highlight"][mode]["hex"]
            # A role names another color, or is a hex of its own.
            colors |= {role: colors.get(value, value) for role, value in roles[mode].items()}
            yield f"Knurl {accent.title()} {mode.title()}", accent, mode, colors


def fill(template, colors):
    return re.sub(r"\{([a-z0-9-]+)\}", lambda match: colors[match[1]], template)


template = (ROOT / "src/style.json").read_text()
(ROOT / "themes").mkdir(exist_ok=True)
themes = []
for name, _, mode, colors in variants():
    style = json.loads(fill(template, colors))
    page = style["editor.background"]
    for kind, look in style["syntax"].items():
        for background, least in BACKGROUNDS.items():
            if kind.startswith("diff."):  # whole lines in a diff file, not tokens in code
                least = min(least, 3.5)
            check(f"{name}: {kind} on {background}", look["color"], style[background], least, page)
        check(f"{name}: selected {kind}", look["color"], style["players"][0]["selection"], 3.5 if kind.startswith("diff.") else 4, page)
    for text in "text", "text.muted", "text.placeholder":
        check(f"{name}: {text}", style[text], style["background"], 4.5)
    themes.append({"name": name, "appearance": mode, "style": style})
    print(name)

family = {"$schema": "https://zed.dev/schema/themes/v0.2.0.json", "name": "Knurl", "author": "campfireshuffle", "themes": themes}
(ROOT / "themes/knurl.json").write_text(json.dumps(family, indent=2) + "\n")
