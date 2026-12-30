"""One fine-line figure for each project, 410 by 178, drawn into its panel."""

from svgkit import circle, line, path, rect
from theme import ALERT, BACK, GOLD, LINE, PANEL, QUIET, SOFT, TEXT


def caseiq(s):
    """Candidate sections being ranked, the best match picked."""
    s.add(s.text(24, 34, "Someone took my phone", "display", 17, TEXT), line("M24 48H386", LINE, 1))
    rows = [("BNS 303", "Theft", 150), ("BNS 304", "Snatching", 112), ("BNS 309", "Robbery", 70), ("BNS 317", "Stolen property", 48)]
    s.add('<g class="pick">', rect(12, 58, 386, 27, GOLD, 3, 'opacity=".13"'), rect(12, 58, 2, 27, GOLD), "</g>")
    for i, (n, name, w) in enumerate(rows):
        y = 76 + i * 28
        s.add(s.text(24, y, n, "bold", 14, TEXT if i == 0 else QUIET), s.text(92, y, name, "text", 14, TEXT if i == 0 else QUIET),
              rect(222, y - 6, 164, 3, PANEL), rect(222, y - 6, w, 3, GOLD if i == 0 else LINE, 0, f'class="grow" style="animation-delay:{i*.15}s"'))


CASEIQ = """
.grow{transform-origin:222px 0;animation:grow 8s ease-out infinite}@keyframes grow{0%,4%{transform:scaleX(0)}26%,100%{transform:scaleX(1)}}
.pick{animation:pick 8s infinite}@keyframes pick{0%,28%{opacity:0}36%,96%{opacity:1}100%{opacity:0}}
"""

SHORE = "M0 74C40 60 66 84 104 70C140 58 158 82 196 70C236 58 262 78 300 64C340 50 372 66 410 54"


def rings(r=1, colour=TEXT):
    """Pressure rings around a storm centre."""
    return "".join(f'<ellipse rx="{a*r:.1f}" ry="{a*r*.8:.1f}" fill="none" stroke="{colour}" stroke-width="1.2" opacity="{o}" stroke-dasharray="{d}"/>'
                   for a, o, d in ((9, 1, "none"), (18, .8, "26 6"), (29, .6, "40 9"), (42, .42, "50 14"), (57, .26, "60 20"))) + circle(0, 0, 2.5, GOLD)


def tempest(s):
    s.add('<clipPath id="shore">', path(SHORE + "V0H0Z"), '</clipPath><g clip-path="url(#shore)">')
    s.add(rect(0, 0, 410, 90, PANEL), line("".join(f"M{x} 0L{x-60} 90" for x in range(20, 500, 14)), LINE, .8, 'opacity=".6"'))
    s.add(circle(214, 66, 60, ALERT, 'class="risk" opacity=".3"'), circle(214, 66, 34, ALERT, 'class="risk" opacity=".45"'), "</g>", line(SHORE, SOFT, 1.5))
    s.add(line("M388 172C344 150 300 134 266 112C244 98 226 82 214 66", GOLD, 1.2, 'stroke-dasharray="2 6"'),
          '<g class="eye"><g class="turn">', rings(), "</g></g>")
    for i, t in enumerate(["72 hours to landfall", "48 hours to landfall", "24 hours to landfall", "Landfall"]):
        s.add(s.text(20, 160, t, "text", 14, GOLD, extra=f'class="clk c{i}"'))


TEMPEST = """
.turn{animation:turn 16s linear infinite}@keyframes turn{to{transform:rotate(-360deg)}}
.eye{transform:translate(320px,142px);animation:eye 14s linear infinite}
@keyframes eye{0%{transform:translate(388px,172px);opacity:0}4%{opacity:1}25%{transform:translate(330px,145px)}50%{transform:translate(272px,116px)}75%,94%{transform:translate(214px,66px);opacity:1}100%{transform:translate(214px,66px);opacity:0}}
.risk{animation:risk 14s infinite}@keyframes risk{0%,34%{opacity:0}74%,94%{opacity:.4}100%{opacity:0}}
.clk{opacity:0}.c0{opacity:1;animation:clk 14s step-end infinite}.c1{animation:clk 14s step-end 3.5s infinite}.c2{animation:clk 14s step-end 7s infinite}.c3{animation:clk 14s step-end 10.5s infinite}
@keyframes clk{0%{opacity:1}25%,100%{opacity:0}}
"""


def armavour(s):
    """A checkout as an agent reads it: boxes, then the one that shouldn't be there."""
    s.add(rect(30, 18, 220, 190, "none", 4, f'stroke="{LINE}" stroke-width="1.2"'), line("M30 40H250", LINE, 1), s.text(42, 34, "Checkout", "text", 12.5, QUIET),
          s.text(44, 66, "Movie ticket", "text", 14, TEXT), s.text(236, 66, "Rs 200", "text", 14, TEXT, "end"),
          rect(44, 82, 11, 11, "none", 2, f'stroke="{SOFT}" stroke-width="1.2"'), line("M46.500 87.500L49 90L53 84.500", GOLD, 1.5),
          s.text(63, 92, "Donation", "text", 14, TEXT), s.text(236, 92, "Rs 1", "text", 14, TEXT, "end"), line("M44 108H236", LINE, 1),
          s.text(44, 130, "Total", "bold", 14, TEXT), s.text(236, 130, "Rs 201", "bold", 14, TEXT, "end"),
          rect(44, 144, 192, 26, "none", 3, f'stroke="{SOFT}" stroke-width="1.2"'), s.text(140, 162, "Pay", "text", 14, TEXT, "middle"))
    s.add('<g class="scan">', rect(31, 0, 218, 1.2, GOLD, 0, 'opacity=".8"'), "</g>",
          '<g class="found">', rect(38, 76, 204, 23, "none", 2, f'stroke="{ALERT}" stroke-width="1.5"'), line("M242 88H282", ALERT, 1.2),
          s.text(290, 84, "Not asked for", "bold", 14, ALERT), s.text(290, 103, "Basket sneaking", "text", 13, QUIET), "</g>")


ARMAVOUR = """
.scan{transform:translateY(178px);animation:scan 8s ease-in-out infinite}@keyframes scan{0%{transform:translateY(18px);opacity:1}40%{transform:translateY(178px);opacity:1}44%,100%{transform:translateY(178px);opacity:0}}
.found{animation:found 8s infinite}@keyframes found{0%,20%{opacity:0}28%,96%{opacity:1}100%{opacity:0}}
"""


def apaar(s):
    """Records sealed one after another, one of them altered."""
    codes = ["7f3a", "c41e", "09bd", "e85c", "52a7"]
    for i, h in enumerate(codes):
        x, bad = 20 + i * 76, i == 3
        c = ALERT if bad else LINE
        if i:
            s.add(line(f"M{x-14} 74H{x}", LINE, 1.2))
        s.add(rect(x, 42, 62, 64, PANEL, 3, f'stroke="{LINE}" stroke-width="1.2"'))
        if bad:
            s.add(rect(x, 42, 62, 64, "none", 3, f'stroke="{c}" stroke-width="1.5" class="bad"'))
        s.add(s.text(x + 9, 60, f"No. {i+1}", "text", 11.5, QUIET), line(f"M{x+9} 70H{x+50}M{x+9} 78H{x+38}", LINE, 1.2), s.text(x + 9, 98, h, "bold", 14, GOLD, extra='class="good"' if bad else ""))
        if bad:
            s.add(s.text(x + 9, 98, "1d06", "bold", 14, ALERT, extra='class="bad"'))
    s.add('<g class="bad">', line("M279 106V128", ALERT, 1.2), s.text(279, 146, "Seal no longer matches", "bold", 14, ALERT, "middle"), "</g>", s.text(20, 26, "Audit log", "text", 13.5, QUIET))


APAAR = """
.bad{animation:bad 9s infinite}@keyframes bad{0%,38%{opacity:0}44%,95%{opacity:1}100%{opacity:0}}
.good{opacity:0;animation:good 9s infinite}@keyframes good{0%,38%{opacity:1}44%,95%{opacity:0}100%{opacity:1}}
"""


def streets(w, h):
    """A plain street grid."""
    return line("".join(f"M{x} 0V{h}" for x in range(34, w, 62)) + "".join(f"M0 {y}H{w}" for y in range(28, h, 40)), LINE, 1, 'opacity=".7"')


def heatpath(s):
    s.add(streets(410, 178), "".join(rect(96 + i * 62, 128, 62, 20, "#48735a", 0, 'opacity=".28"') for i in range(4)), rect(76, 68, 20, 60, "#48735a", 0, 'opacity=".28"'))
    s.add(line("M34 68H344V148", ALERT, 2), line("M34 68H96V148H344", GOLD, 2.5), circle(34, 68, 5, BACK, f'stroke="{TEXT}" stroke-width="2"'), circle(344, 148, 5, BACK, f'stroke="{TEXT}" stroke-width="2"'),
          s.text(217, 58, "in the sun", "text", 13, ALERT, "middle"), s.text(222, 168, "in shade", "text", 13, GOLD, "middle"),
          '<g class="walk">', circle(0, 0, 9, GOLD, 'opacity=".25"'), circle(0, 0, 4, TEXT), "</g>")


HEATPATH = """
.walk{transform:translate(344px,148px);animation:walk 11s linear infinite}
@keyframes walk{0%{transform:translate(34px,68px)}14%{transform:translate(96px,68px)}32%{transform:translate(96px,148px)}88%,100%{transform:translate(344px,148px)}}
"""

FIGURES = {"caseiq": (caseiq, CASEIQ), "tempest": (tempest, TEMPEST), "armavour": (armavour, ARMAVOUR), "apaar": (apaar, APAAR), "heatpath": (heatpath, HEATPATH)}
