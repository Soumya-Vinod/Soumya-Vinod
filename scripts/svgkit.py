"""Small SVG helper: palette, text drawn as outlines, and the rabbit.

GitHub shows README images without loading web fonts, so text is drawn as
shapes from glyphs.json (Caprasimo and Nunito, both SIL Open Font License).
Only the Python standard library is used.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

MOSS = "#1c251e"    # page of the picture
PINE = "#28352a"    # panels
FERN = "#4f6647"    # lines, quiet shapes
SAGE = "#a9bf94"    # main green
CREAM = "#f4f0da"   # text
BUTTER = "#f3d583"  # lamps, highlights
RUST = "#d98a54"    # anything that went wrong
BARK = "#8f5233"
FUR = "#d8b48e"     # the rabbit
FUR_DARK = "#b08561"
BLUSH = "#efb9a6"
PLUM = "#74496a"


class Svg:
    def __init__(self, w, h, title, desc="", css=""):
        self.w, self.h, self.title, self.desc, self.css = w, h, title, desc, css
        self.body, self.used, self.gap = [], {}, 0  # gap: empty space below

    def add(self, *parts):
        self.body.extend(parts)

    def width(self, s, font, size):
        f = FONTS[font]
        return sum(f["glyphs"].get(c, f["glyphs"]["?"])[0] for c in s) * size / f["upm"]

    def text(self, x, y, s, font="text", size=16, fill=CREAM, anchor="start", extra=""):
        f = FONTS[font]
        total = self.width(s, font, size)
        x -= {"start": 0, "middle": total / 2, "end": total}[anchor]
        k = size / f["upm"]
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
            f'<defs>{defs}<clipPath id="frame"><rect width="{self.w}" height="{self.h}" rx="16"/>'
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


RABBIT_CSS = """
.blink{animation:blink 5.2s infinite;transform-box:fill-box;transform-origin:center}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
.ear{animation:ear 7s infinite;transform-origin:-28px -44px}
@keyframes ear{0%,84%,95%,100%{transform:rotate(0)}88%{transform:rotate(-8deg)}91.5%{transform:rotate(3deg)}}
.nose{animation:nose 2.6s infinite}
@keyframes nose{0%,70%,80%,90%,100%{transform:none}75%,85%{transform:translateY(-1.6px)}}
"""


def rabbit_head():
    """Front view, centred on 0,0, about 150 wide. One ear up, one ear folded."""
    lens = f'stroke="{PINE}" stroke-width="4"'
    fine = f'stroke="{FUR_DARK}" stroke-width="2" stroke-linecap="round"'
    return "".join([
        f'<g class="ear">{path("M-46 -36C-62 -74 -60 -122 -42 -132C-22 -132 -8 -84 -10 -44Z", FUR)}'
        f'{path("M-37 -46C-48 -78 -48 -108 -40 -117C-28 -112 -20 -80 -20 -50Z", BLUSH)}</g>',
        path("M10 -44C8 -78 18 -108 38 -112C54 -106 58 -70 46 -36Z", FUR),
        path("M20 -50C20 -74 26 -92 36 -96C44 -88 46 -66 37 -46Z", BLUSH),
        path("M20 -96C28 -118 56 -118 72 -100C84 -86 88 -68 82 -58C70 -58 58 -72 44 -82C34 -89 24 -90 20 -96Z", FUR_DARK),
        path("M0 -56C44 -56 68 -30 73 2C78 34 46 62 0 62C-46 62 -78 34 -73 2C-68 -30 -44 -56 0 -56Z", FUR),
        path("M-12 -55C-8 -40 -7 -26 0 -14C7 -26 8 -40 12 -55C4 -57 -4 -57 -12 -55Z", CREAM),
        circle(-52, 30, 10, BLUSH, 'opacity=".75"'), circle(52, 30, 10, BLUSH, 'opacity=".75"'),
        f'<ellipse cx="-13" cy="38" rx="21" ry="17" fill="{CREAM}"/>',
        f'<ellipse cx="13" cy="38" rx="21" ry="17" fill="{CREAM}"/>',
        path("M-7 47H7V56C7 59 5 60 3.500 60H-3.500C-5 60 -7 59 -7 56Z", "#ffffff"),
        path("M0 48V60", extra=f'stroke="{FUR_DARK}" stroke-width="1.500"'),
        f'<g class="blink"><ellipse cx="-31" cy="6" rx="7" ry="9" fill="{MOSS}"/>'
        f'<ellipse cx="31" cy="6" rx="7" ry="9" fill="{MOSS}"/>'
        f'<circle cx="-29" cy="2.500" r="2.500" fill="{CREAM}"/><circle cx="33" cy="2.500" r="2.500" fill="{CREAM}"/></g>',
        circle(-31, 6, 20, "none", lens), circle(31, 6, 20, "none", lens),
        path("M-11 4C-6 -1 6 -1 11 4", extra=lens),
        '<g class="nose">', path("M-8 27C-8 23 8 23 8 27C8 32 3 35 0 35C-3 35 -8 32 -8 27Z", "#c9786a"), "</g>",
        path("M0 35V41M-9 44C-6 48 -2 47 0 41C2 47 6 48 9 44", extra=f'stroke="{MOSS}" stroke-width="2.500" stroke-linecap="round"'),
        path("M-38 36L-62 32M-38 42L-61 45M38 36L62 32M38 42L61 45", extra=fine),
    ])


def panel(svg):
    svg.add(rect(0, 0, svg.w, svg.h, MOSS))
