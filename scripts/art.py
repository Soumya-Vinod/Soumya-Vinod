"""The pictures: banner, project scenes, bookshelf and link buttons."""
import datetime as dt
import math
import random

from svgkit import (BARK, BUTTER, CREAM, FERN, FUR_DARK, MOSS, PINE, RABBIT_CSS, RUST, SAGE,
                    Svg, circle, panel, path, rabbit_head, rect)

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))

NIGHT = "#33473c"


def day(iso):
    d = dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(IST)
    return f"{d.day} {d:%b %Y}"


def fit(s, text, font, size, width):
    """Shorten text with an ellipsis so it fits the space."""
    if s.width(text, font, size) <= width:
        return text
    while text and s.width(text + "...", font, size) > width:
        text = text[:-1]
    return text.rstrip() + "..."


def line(d, color=FERN, w=2, extra=""):
    return path(d, extra=f'stroke="{color}" stroke-width="{w}" stroke-linecap="round" '
                         f'stroke-linejoin="round" {extra}')


# ---------------------------------------------------------------- hero
def hero(recent, show_messages=False):
    """recent: newest first, [{repo, date, message}] from GitHub."""
    n = max(len(recent), 1)
    step = 100 / n
    cycle = "animation:now %.1fs infinite" % (n * 3.6) if n > 1 else "opacity:1"
    css = RABBIT_CSS + f"""
.lamp{{animation:lamp 3.6s ease-in-out infinite}}
@keyframes lamp{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.steam{{animation:steam 4s ease-in-out infinite}}
@keyframes steam{{0%{{opacity:0;transform:translateY(8px)}}40%{{opacity:.7}}100%{{opacity:0;transform:translateY(-12px)}}}}
.now{{opacity:0;{cycle}}}
.now.first{{opacity:1}}
@keyframes now{{0%{{opacity:0;transform:translateY(6px)}}2%,{step-2:.1f}%{{opacity:1;transform:none}}{step:.1f}%,100%{{opacity:0;transform:none}}}}
.rain{{animation:rain 1.5s linear infinite}}
@keyframes rain{{from{{transform:translate(12px,-60px)}}to{{transform:translate(0,0)}}}}
.paw{{animation:paw .5s ease-in-out infinite alternate}}
@keyframes paw{{to{{transform:translateY(-5px)}}}}
.glow{{animation:lamp 6s ease-in-out infinite}}
"""
    s = Svg(900, 400, "Soumya Vinod. I build AI that has to show its evidence.",
            "A rabbit in round glasses types on a laptop at a desk by a rainy window, "
            "under a string of fairy lights.", css)
    panel(s)
    # window
    rng = random.Random(4)
    s.add('<clipPath id="win"><rect x="560" y="62" width="290" height="220" rx="10"/></clipPath>',
          '<g clip-path="url(#win)">', rect(560, 62, 290, 220, NIGHT),
          circle(800, 112, 24, CREAM, 'opacity=".9"'), circle(790, 106, 21, NIGHT),
          path("M560 230C600 196 650 206 690 226C740 196 800 192 850 216V282H560Z", "#2a3c31"),
          path("M560 256C620 234 700 250 760 244C800 240 830 246 850 250V282H560Z", "#213027"))
    # same field shifted by one period so the loop has no seam
    base = [(rng.randrange(560, 862), rng.randrange(60)) for _ in range(9)]
    drops = "".join(f"M{x - 12*k:.0f} {62 + y + 60*k}l-3 14" for k in range(-1, 5) for x, y in base)
    s.add('<g class="rain">', line(drops, SAGE, 1.6, 'opacity=".5"'), "</g></g>",
          rect(560, 62, 290, 220, "none", 10, f'stroke="{FERN}" stroke-width="8"'),
          line("M705 62V282", FERN, 6), rect(546, 280, 318, 12, FERN, 4))
    # fairy lights
    pts = [(-10, 22), (225, 26), (460, 20), (700, 28), (910, 18)]
    d = f"M{pts[0][0]} {pts[0][1]}"
    bulbs = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx, my = (x0 + x1) / 2, max(y0, y1) + 34
        d += f"Q{mx} {my} {x1} {y1}"
        for t in (.12, .31, .5, .69, .88):
            bulbs.append(((1-t)**2*x0 + 2*t*(1-t)*mx + t*t*x1, (1-t)**2*y0 + 2*t*(1-t)*my + t*t*y1))
    s.add(line(d, FERN, 2))
    for i, (x, y) in enumerate(bulbs):
        s.add(f'<g class="lamp" style="animation-delay:{-(i*7 % 18)/5}s">',
              circle(f"{x:.0f}", f"{y+8:.0f}", 12, BUTTER, 'opacity=".16"'),
              circle(f"{x:.0f}", f"{y+7:.0f}", 5, BUTTER), "</g>")
    # desk
    s.add(rect(0, 340, 900, 60, "#3a3527"), rect(0, 340, 900, 7, "#6b5b3b"))
    # rabbit
    s.add('<g transform="translate(700 214)">',
          path("M-52 50C-76 84 -82 110 -82 130H82C82 110 76 84 52 50Z", SAGE),
          path("M-26 54C-18 70 -8 76 0 78C8 76 18 70 26 54Z", CREAM),
          line("M-54 128C-52 112 -50 104 -46 96M54 128C52 112 50 104 46 96", FERN, 3),
          rabbit_head(), "</g>")
    # laptop, seen from behind
    s.add('<g class="glow">', path("M612 262L790 262L770 214H632Z", BUTTER, 'opacity=".07"'), "</g>",
          path("M618 270C618 264 622 260 628 260H772C778 260 782 264 782 270L790 340H610Z", FERN),
          path("M618 270C618 264 622 260 628 260H772C778 260 782 264 782 270L782.6 275H617.4Z", "#64805a"),
          circle(700, 302, 9, BUTTER, 'opacity=".85"'),
          rect(596, 336, 208, 8, "#64805a", 4))
    s.add('<g class="paw">', path("M604 338C600 318 632 316 632 338Z", FUR_DARK), "</g>",
          '<g class="paw" style="animation-delay:-.25s">', path("M768 338C768 316 800 318 796 338Z", FUR_DARK), "</g>")
    # tea
    s.add('<g class="steam">', line("M508 294c-8 -10 8 -16 0 -28M524 294c-8 -10 8 -16 0 -28", CREAM, 3, 'opacity=".6"'), "</g>",
          path("M492 302H540V326C540 335 534 340 526 340H506C498 340 492 335 492 326Z", SAGE),
          line("M540 308C556 306 556 328 539 328", SAGE, 5))
    # case files
    s.add(rect(824, 326, 88, 14, BARK, 2), rect(834, 313, 80, 13, BUTTER, 2), rect(828, 300, 80, 13, SAGE, 2))
    # words
    s.add(s.text(44, 140, "Soumya Vinod", "display", 62, CREAM),
          s.text(46, 186, "I build AI that has to show its evidence.", "bold", 21.5, SAGE),
          s.text(46, 216, "Full-stack and AI/ML developer, final-year MCA, Mumbai", "text", 16.5, CREAM))
    if recent:
        s.add(s.text(46, 268, "On the desk", "bold", 16, BUTTER))
    for i, c in enumerate(recent):
        words = c["message"] if show_messages and c["message"] else "latest commit"
        tail = f", {day(c['date'])}"
        words = fit(s, f"{c['repo']}: {words}", "text", 16.5, 415 - s.width(tail, "text", 16.5)) + tail
        s.add(s.text(46, 292, words, "text", 16.5, CREAM,
                     extra=f'class="now{" first" if i == 0 else ""}" style="animation-delay:{i*3.6:.1f}s"'))
    return s


# ---------------------------------------------------------------- cards
def caseiq(s):
    s.add(rect(16, 26, 180, 40, SAGE, 12), path("M36 64V80L54 64Z", SAGE),
          s.text(106, 51, "Someone took my phone", "bold", 13.5, MOSS, "middle"))
    s.add(rect(214, 16, 172, 190, CREAM, 6))
    ws = [120, 142, 96, 138, 130, 144, 88, 136]
    for i, w in enumerate(ws):
        s.add(rect(230, 34 + i * 17, w, 6, "#b9bda0", 3))
    s.add(rect(224, 78, 152, 36, BUTTER, 4, 'class="hl" opacity=".75"'))
    s.add(rect(230, 85, 138, 6, BARK, 3), rect(230, 102, 130, 6, BARK, 3))
    s.add('<g class="scan">', circle(0, 0, 25, CREAM, 'opacity=".25"'),
          circle(0, 0, 25, "none", f'stroke="{BARK}" stroke-width="6"'),
          line("M18 18L40 40", BARK, 9), "</g>")
    s.add('<g class="cite">', rect(20, 104, 168, 46, PINE, 10, f'stroke="{BUTTER}" stroke-width="2"'),
          s.text(104, 124, "BNS section 303", "bold", 14, BUTTER, "middle"),
          s.text(104, 141, "theft, quoted from the Act", "text", 12, CREAM, "middle"), "</g>")


CASEIQ = """
.scan{transform:translate(352px,128px);animation:scan 7s ease-in-out infinite}
@keyframes scan{0%{transform:translate(250px,40px)}18%{transform:translate(352px,58px)}34%{transform:translate(256px,84px)}48%,86%{transform:translate(352px,128px)}100%{transform:translate(250px,40px)}}
.hl{transform-origin:224px 0;animation:hl 7s infinite}
@keyframes hl{0%,34%{transform:scaleX(0)}48%,90%{transform:scaleX(1);opacity:.75}98%,100%{transform:scaleX(1);opacity:0}}
.cite{animation:cite 7s infinite}
@keyframes cite{0%,50%{opacity:0;transform:translateX(24px)}57%,90%{opacity:1;transform:none}98%,100%{opacity:0}}
"""


def tempest(s):
    s.add(rect(0, 0, 410, 178, "#223531"))
    coast = "M0 0H410V70C380 82 366 62 340 78C318 92 300 74 276 88C250 104 236 82 210 94C184 106 160 84 132 98C104 110 84 88 56 100C36 108 16 96 0 102Z"
    s.add(f'<clipPath id="land">{path(coast)}</clipPath>', '<g clip-path="url(#land)">', rect(0, 0, 410, 178, FERN))
    rng = random.Random(2)
    pts = {(r, c): (c * 47 - 24 + rng.randrange(-13, 14), r * 31 - 14 + rng.randrange(-9, 10))
           for r in range(6) for c in range(11)}
    for r in range(5):
        for c in range(10):
            quad = [pts[r, c], pts[r, c + 1], pts[r + 1, c + 1], pts[r + 1, c]]
            cx, cy = sum(q[0] for q in quad) / 4, sum(q[1] for q in quad) / 4
            d = "M" + "L".join(f"{x} {y}" for x, y in quad) + "Z"
            edge = f'stroke="{FERN}" stroke-width="3" stroke-linejoin="round"'
            s.add(path(d, "#6b8760", edge))
            dist = math.hypot(cx - 222, cy - 78)
            if dist < 105:
                s.add(path(d, RUST if dist < 52 else BUTTER,
                           edge + f' class="blk" style="animation-delay:{dist/90:.2f}s" opacity=".9"'))
    s.add("</g>")
    s.add(line("M372 176C340 150 300 138 268 120C246 106 232 92 222 78", CREAM, 2, 'stroke-dasharray="3 8" opacity=".7"'))
    arm = "M0 -9C26 -16 40 4 30 26C32 8 18 -4 0 9Z"
    s.add('<g class="eye"><g class="spin">',
          "".join(f'<g transform="rotate({a})">{path(arm, CREAM, "opacity=\'.92\'")}</g>' for a in (0, 90, 180, 270)),
          circle(0, 0, 12, CREAM), circle(0, 0, 5, "#223531"), "</g></g>")
    s.add(rect(16, 136, 150, 28, MOSS, 8))
    for i, t in enumerate(["72 h to landfall", "48 h to landfall", "24 h to landfall", "Landfall"]):
        s.add(s.text(91, 155, t, "bold", 13.5, BUTTER, "middle", f'class="clk c{i}"'))


TEMPEST = """
.spin{animation:spin 3s linear infinite}@keyframes spin{to{transform:rotate(-360deg)}}
.eye{transform:translate(340px,152px);animation:eye 10s linear infinite}
@keyframes eye{0%{transform:translate(372px,176px)}25%{transform:translate(318px,144px)}50%{transform:translate(268px,120px)}75%,92%{transform:translate(222px,78px);opacity:1}97%,100%{transform:translate(222px,78px);opacity:0}}
.blk{animation:blk 10s infinite backwards}
@keyframes blk{0%,38%{opacity:0}58%,88%{opacity:.9}96%,100%{opacity:0}}
.clk{opacity:0}.c0{opacity:1;animation:clk 10s step-end infinite}.c1{animation:clk 10s step-end 2.5s infinite}.c2{animation:clk 10s step-end 5s infinite}.c3{animation:clk 10s step-end 7.5s infinite}
@keyframes clk{0%{opacity:1}25%,100%{opacity:0}}
"""


def armavour(s):
    s.add(rect(70, 14, 270, 180, CREAM, 10), s.text(90, 42, "Checkout", "display", 18, MOSS),
          s.text(90, 70, "Movie ticket", "text", 14.5, MOSS), s.text(320, 70, "Rs 200", "bold", 14.5, MOSS, "end"))
    s.add(rect(82, 82, 246, 28, BUTTER, 5, 'class="sneak"'),
          rect(90, 88, 16, 16, "none", 3, f'stroke="{MOSS}" stroke-width="2"'),
          line("M94 96L97 100L103 92", BARK, 3, 'class="sneak"'),
          s.text(114, 101, "Donate to charity", "text", 14.5, MOSS),
          s.text(320, 101, "+ Rs 1", "bold", 14.5, BARK, "end", 'class="sneak"'))
    s.add(rect(90, 122, 230, 38, FERN, 8),
          s.text(205, 146, "Pay Rs 200", "bold", 15.5, CREAM, "middle", 'class="before"'),
          s.text(205, 146, "Pay Rs 201", "bold", 15.5, CREAM, "middle", 'class="sneak"'))
    s.add('<g class="cur">', path("M0 0L0 26L7 20L12 31L17 29L12 18L21 18Z", MOSS, f'stroke="{CREAM}" stroke-width="2"'), "</g>")


ARMAVOUR = """
.cur{transform:translate(262px,140px);animation:cur 6s ease-in-out infinite}
@keyframes cur{0%{transform:translate(360px,40px)}22%{transform:translate(300px,66px)}60%{transform:translate(262px,140px)}66%{transform:translate(262px,140px) scale(.82)}72%,90%{transform:translate(262px,140px)}100%{transform:translate(360px,40px)}}
.sneak{animation:sneak 6s step-end infinite}@keyframes sneak{0%{opacity:0}36%{opacity:1}96%,100%{opacity:0}}
.before{opacity:0;animation:before 6s step-end infinite}@keyframes before{0%{opacity:1}36%{opacity:0}96%,100%{opacity:1}}
"""


def heatpath(s):
    s.add(rect(0, 0, 410, 178, "#2c3a2d"))
    for x, y, w, h in [(-10, -10, 92, 66), (110, -10, 84, 66), (222, -10, 84, 66), (334, -10, 90, 66),
                       (-10, 86, 92, 38), (110, 86, 84, 38), (222, 86, 84, 38), (334, 86, 90, 38),
                       (-10, 154, 92, 40), (110, 154, 84, 40), (222, 154, 84, 40), (334, 154, 90, 40)]:
        s.add(rect(x, y, w, h, FERN, 5, 'opacity=".55"'))
    s.add(circle(372, 30, 40, BUTTER, 'class="sun" opacity=".18"'), circle(372, 30, 20, BUTTER))
    hot = "M34 71H376V139"
    cool = "M34 71H96V139H376"
    s.add(line(hot, RUST, 8, 'opacity=".95"'), line(cool, SAGE, 8))
    for x, y in [(120, 126), (150, 151), (178, 125), (212, 151), (244, 125), (276, 151), (306, 125), (340, 151), (82, 100), (109, 112)]:
        s.add(circle(x, y, 11, "#7d9a6b"), circle(x - 3, y - 3, 5, SAGE))
    s.add(circle(34, 71, 9, CREAM), path("M376 141C362 124 364 108 376 108C388 108 390 124 376 141Z", CREAM), circle(376, 119, 4, FERN))
    s.add('<g class="walk">', circle(0, 0, 9, MOSS), circle(0, 0, 6, BUTTER), "</g>")
    s.add(s.text(210, 60, "hot", "bold", 14, RUST, "middle"))


HEATPATH = """
.walk{transform:translate(220px,139px);animation:walk 8s linear infinite}
@keyframes walk{0%{transform:translate(34px,71px)}13%{transform:translate(96px,71px)}27%{transform:translate(96px,139px)}85%,100%{transform:translate(370px,139px)}}
.sun{transform-origin:372px 30px;animation:sun 4s ease-in-out infinite}@keyframes sun{50%{transform:scale(1.35)}}
"""


def apaar(s):
    xs = [22, 98, 174, 250, 326]
    s.add(line("M50 74H360", FERN, 6), line("M50 74H360", BUTTER, 6, 'class="flow" stroke-dasharray="14 20"'))
    for i, x in enumerate(xs):
        bad = i == 3
        s.add(f'<g class="{"bad" if bad else "ok"}">', rect(x, 42, 62, 64, RUST if bad else SAGE, 9),
              rect(x + 11, 54, 40, 6, MOSS, 3), rect(x + 11, 66, 28, 6, MOSS, 3), rect(x + 11, 78, 34, 6, MOSS, 3), "</g>")
        if bad:
            s.add(rect(x, 42, 62, 64, SAGE, 9, 'class="good"'), '<g class="good">',
                  rect(x + 11, 54, 40, 6, MOSS, 3), rect(x + 11, 66, 28, 6, MOSS, 3), rect(x + 11, 78, 34, 6, MOSS, 3), "</g>")
    s.add('<g class="flag">', rect(168, 126, 220, 32, PINE, 9, f'stroke="{RUST}" stroke-width="2"'),
          s.text(278, 147, "Record 4 was edited", "bold", 14.5, CREAM, "middle"), line("M281 126V112", RUST, 3), "</g>")
    s.add(s.text(24, 147, "Audit log", "bold", 14.5, SAGE))


APAAR = """
.flow{animation:flow 1.4s linear infinite}@keyframes flow{to{stroke-dashoffset:-34}}
.bad{animation:shake 7s infinite}@keyframes shake{0%,46%,56%,100%{transform:none}48%,52%{transform:translateX(-4px)}50%,54%{transform:translateX(4px)}}
.good{opacity:0;animation:good 7s step-end infinite}@keyframes good{0%{opacity:1}46%{opacity:0}95%,100%{opacity:1}}
.flag{animation:flag 7s infinite}@keyframes flag{0%,54%{opacity:0;transform:translateY(8px)}60%,92%{opacity:1;transform:none}95%,100%{opacity:0}}
"""


CARDS = {
    "caseiq": ("Soumya-Vinod/CaseIQ", "CaseIQ",
               ["Answers Indian criminal law questions", "from the Acts, and cites the section."], caseiq, CASEIQ),
    "tempest": ("Soumya-Vinod/Tempest", "Tempest",
                ["Shows which roads and hospitals a cyclone", "will cut off, before it lands."], tempest, TEMPEST),
    "armavour": ("Soumya-Vinod/Armavour", "Armavour",
                 ["Tests whether AI shopping agents get", "fooled by illegal dark patterns."], armavour, ARMAVOUR),
    "apaar": ("Soumya-Vinod/apaar-integrity-platform", "APAAR Integrity Platform",
              ["Catches over-admission and duplicate", "students across colleges."], apaar, APAAR),
    "heatpath": ("chinmay161/HeatPath", "HeatPath",
                 ["Walking routes that pick the shade", "over the shortest road."], heatpath, HEATPATH),
}


# ---------------------------------------------------------------- shelf
def _plant(x, y):
    return ['<g class="sway" style="transform-origin:%dpx %dpx">' % (x + 38, y - 40)] + [
        f'<g transform="translate({x+38} {y-48}) rotate({a})">' + path(f"M0 0C-13 {-l*.4:.0f} -10 {-l*.8:.0f} 0 {-l}C10 {-l*.8:.0f} 13 {-l*.4:.0f} 0 0Z", "#7d9a6b")
        + line(f"M0 -4V{-l+12}", FERN, 2) + "</g>" for a, l in [(-58, 52), (-30, 70), (0, 80), (28, 68), (56, 54)]] + [
        "</g>", path(f"M{x+14} {y-52}H{x+62}L{x+55} {y}H{x+21}Z", BARK), rect(x + 10, y - 58, 56, 10, RUST, 3)]


def _trophy(x, y):
    return [path(f"M{x+18} {y-84}H{x+58}C{x+58} {y-52} {x+50} {y-44} {x+38} {y-42}C{x+26} {y-44} {x+18} {y-52} {x+18} {y-84}Z", BUTTER),
            line(f"M{x+18} {y-76}C{x+2} {y-78} {x+6} {y-54} {x+24} {y-54}M{x+58} {y-76}C{x+74} {y-78} {x+70} {y-54} {x+52} {y-54}", BUTTER, 5),
            rect(x + 34, y - 44, 8, 16, "#c9a24f"), rect(x + 18, y - 28, 40, 28, BARK, 3),
            line(f"M{x+27} {y-74}V{y-58}", CREAM, 4, 'class="shine"')]


def _lamp(x, y):
    return [f'<ellipse class="warm" cx="{x+44}" cy="{y-46}" rx="62" ry="44" fill="{BUTTER}" opacity=".16"/>',
            path(f"M{x+22} {y-96}H{x+66}L{x+80} {y-56}H{x+8}Z", BUTTER), rect(x + 41, y - 56, 6, 50, BARK), rect(x + 24, y - 8, 40, 8, BARK, 4)]


def _globe(x, y):
    return [circle(x + 38, y - 52, 29, "#5f8f86"), f'<clipPath id="gl"><circle cx="{x+38}" cy="{y-52}" r="29"/></clipPath><g clip-path="url(#gl)"><g class="turn">'
            + "".join(path(f"M{x+dx} {y-70}c14 -10 26 0 20 12c10 6 0 22 -10 26c-4 -12 -18 -14 -10 -38Z", SAGE) for dx in (-60, 14, 88)) + "</g></g>",
            line(f"M{x+38} {y-88}A36 36 0 1 1 {x+12} {y-26}", BUTTER, 4), rect(x + 34, y - 20, 8, 14, BARK), rect(x + 18, y - 8, 40, 8, BARK, 4)]


def _mug(x, y):
    return ['<g class="steam">', line(f"M{x+20} {y-48}c-7 -9 7 -14 0 -24M{x+34} {y-48}c-7 -9 7 -14 0 -24", CREAM, 3, 'opacity=".6"'), "</g>",
            path(f"M{x+6} {y-40}H{x+48}V{y-12}C{x+48} {y-4} {x+42} {y} {x+35} {y}H{x+19}C{x+12} {y} {x+6} {y-4} {x+6} {y-12}Z", SAGE),
            line(f"M{x+48} {y-34}C{x+62} {y-36} {x+62} {y-14} {x+47} {y-14}", SAGE, 5)]


def _glass(x, y):
    return [f'<g transform="translate({x+32} {y-56}) rotate(8)">', circle(0, 0, 25, CREAM, 'opacity=".15"'), circle(0, 0, 25, "none", f'stroke="{RUST}" stroke-width="7"'),
            line("M0 28V52", BARK, 10), "</g>"]


THINGS = [(("trophy", 78), ("plant", 78), ("glass", 66)), (("lamp", 92), ("mug", 66), ("plant", 78)),
          (("globe", 80), ("plant", 78), ("glass", 66), ("mug", 66), ("lamp", 92))]
DRAW = {"plant": _plant, "trophy": _trophy, "mug": _mug, "glass": _glass, "globe": _globe, "lamp": _lamp}


LEVELS = [("Languages", "Backend", "Databases"), ("Frontend", "AI and data"), ("Testing", "Hosting")]


def shelf(groups, keep=()):
    """groups: [(label, [(tool, repos using it), ...]), ...]. More repos, taller book. keep: tools never dropped."""
    looks = [(SAGE, MOSS), (BUTTER, MOSS), ("#64805a", CREAM), (CREAM, MOSS), (BARK, CREAM), ("#879f76", MOSS), (RUST, MOSS)]
    css = """
.pull{animation:pull 40s ease-in-out infinite}@keyframes pull{0%,1%,6%,100%{transform:none}2.500%,4.500%{transform:translateY(-12px)}}
.sway{animation:sway 6s ease-in-out infinite}@keyframes sway{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(3deg)}}
.warm{animation:warm 4s ease-in-out infinite}@keyframes warm{50%{opacity:.3}}
.steam{animation:steam 4s ease-in-out infinite}@keyframes steam{0%{opacity:0;transform:translateY(8px)}40%{opacity:.7}100%{opacity:0;transform:translateY(-10px)}}
.turn{animation:turn 16s linear infinite}@keyframes turn{to{transform:translateX(74px)}}
.shine{animation:warm2 3s ease-in-out infinite}@keyframes warm2{50%{opacity:.2}}
"""
    s = Svg(900, 670, "", "One book for each tool. Taller books are used in more repos.", css)
    s.add(rect(0, 0, 900, 670, "#3a3527"), rect(16, 16, 868, 196, MOSS), rect(16, 242, 868, 184, MOSS), rect(16, 456, 868, 184, MOSS))
    for x in range(58, 884, 62):
        s.add(line(f"M{x} 16V212M{x} 242V426M{x} 456V640", "#232e25", 2))
    levels = [[g for g in groups if g[0] in names] for names in LEVELS]
    top = max([n for _, g in groups for _, n in g], default=1)
    shown, i = [], 0
    for level, y, things in zip(levels, (212, 426, 640), THINGS):
        span = lambda g, label: max(len(g) * 32, s.width(label, "bold", 13) + 8)
        level = [(label, list(g)) for label, g in level]
        while sum(span(g, l) + 16 for l, g in level) > 700:       # full: drop the least used tool
            spare = [(n, g, b) for _, g in level for b, n in g if b not in keep]
            if not spare:
                break
            n, g, b = min(spare, key=lambda r: (r[0], -len(r[1])))
            g.remove((b, n))
        x = 34
        for label, g in level:
            w = span(g, label)
            bx = x + (w - len(g) * 32) / 2
            for b, uses in g:
                h = min(max(s.width(b, "bold", 15) + 32, 70 + 86 * uses / top), 166)
                bg, fg = looks[i % len(looks)]
                s.add(f'<g class="pull" style="animation-delay:{i*7 % 40}s">', rect(f"{bx:.0f}", f"{y-h:.0f}", 30, f"{h:.0f}", bg, 3),
                      rect(f"{bx:.0f}", f"{y-h+8:.0f}", 30, 3, fg, 0, 'opacity=".45"'), rect(f"{bx:.0f}", y - 11, 30, 3, fg, 0, 'opacity=".45"'),
                      f'<g transform="translate({bx+20.5:.1f} {y-18}) rotate(-90)">', s.text(0, 0, b, "bold", 15, fg), "</g></g>")
                shown.append(b)
                bx += 32
                i += 1
            s.add(s.text(x + w / 2, y + 20, label, "bold", 13, BUTTER, "middle"))
            x += w + 16
        for name, w in things:
            if x + w > 880:
                continue
            s.add(*DRAW[name](round(x), y))
            x += w + 8
    s.add(rect(16, 212, 868, 5, "#6b5b3b"), rect(16, 426, 868, 5, "#6b5b3b"), rect(16, 640, 868, 5, "#6b5b3b"))
    for k in range(18):                                            # fairy lights along the top
        s.add(circle(42 + k * 48, 24 + (k % 2) * 5, 4.5, BUTTER, f'class="warm" opacity=".95" style="animation-delay:-{k*.7 % 4:.1f}s"'))
    s.title = "My shelf: " + ", ".join(shown)
    return s


def button(label, fill=SAGE):
    s = Svg(10, 48, label)
    s.w = round(s.width(label, "bold", 16.5) + 54)
    s.add(rect(0, 0, s.w, 48, fill), circle(18, 24, 5, MOSS), s.text(34, 30, label, "bold", 16.5, MOSS))
    return s
