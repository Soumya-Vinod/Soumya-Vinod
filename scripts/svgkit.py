"""Small SVG helper: palette, text drawn as outlines, and basic shapes.

GitHub shows README images without loading web fonts, so text is drawn as
shapes from glyphs.json (Spectral and Public Sans, both SIL Open Font License).
Only the Python standard library is used.
"""
import json
from html import escape
from pathlib import Path

import theme

ROOT = Path(__file__).resolve().parent.parent
FONTS = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

# Public Sans runs wider than it looks, so it is set slightly smaller
FIT = {"display": 1, "text": .94, "bold": .93}


class Svg:
    def __init__(self, w, h, title, desc="", css=""):
        self.w, self.h, self.title, self.desc, self.css = w, h, title, desc, css
        self.body, self.used, self.gap = [], {}, 0  # gap: empty space below

    def add(self, *parts):
        self.body.extend(parts)

    def width(self, s, font, size):
        f = FONTS[font]
        return sum(f["glyphs"].get(c, f["glyphs"]["?"])[0] for c in s) * size * FIT[font] / f["upm"]

    def text(self, x, y, s, font="text", size=16, fill=theme.TEXT, anchor="start", extra=""):
        f = FONTS[font]
        total = self.width(s, font, size)
        x -= {"start": 0, "middle": total / 2, "end": total}[anchor]
        k = size * FIT[font] / f["upm"]
        out, pen = [], 0
        for c in s:
            adv, d = f["glyphs"].get(c, f["glyphs"]["?"])
            if d:
                gid = f"{font[0]}{ord(c)}"
                self.used[gid] = d
                out.append(f'<use href="#{gid}" x="{pen}"/>')
            pen += adv
        return (f'<g {extra}><g fill="{fill}" transform="translate({x:.1f} {y:.1f}) '
                f'scale({k:.5f} {-k:.5f})">{"".join(out)}</g></g>')

    def render(self):
        defs = "".join(f'<path id="{i}" d="{d}"/>' for i, d in sorted(self.used.items()))
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h + self.gap}" '
            f'width="{self.w}" height="{self.h + self.gap}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(self.title)}</title><desc id="d">{escape(self.desc)}</desc>'
            f'<style>{self.css}@media (prefers-reduced-motion:reduce)'
            f'{{*{{animation:none!important}}}}</style>'
            f'<defs>{defs}<clipPath id="frame"><rect width="{self.w}" height="{self.h}" rx="6"/>'
            f'</clipPath></defs><g clip-path="url(#frame)">{"".join(self.body)}</g></svg>\n')

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.render(), encoding="utf-8", newline="\n")


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def path(d, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def line(d, color=theme.LINE, w=1.5, extra=""):
    return path(d, extra=f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}')
