"""Pictures for the parts of the README you can open: each one is the result of a choice."""
import math
import random

from art import line
from svgkit import BUTTER, CREAM, FERN, MOSS, PINE, RUST, SAGE, Svg, circle, path, rect

W, H = 900, 250


def board(title, desc="", css=""):
    s = Svg(W, H, title, desc, css)
    s.add(rect(0, 0, W, H, MOSS))
    return s


def caption(s, x, head, lines, colour=BUTTER, y=92):
    s.add(s.text(x, y, head, "display", 24, colour))
    for i, l in enumerate(lines):
        s.add(s.text(x, y + 32 + i * 24, l, "text", 16, CREAM))


# ------------------------------------------------- CaseIQ: ask it something
STOPS = ["Safety check", "Find the law", "Is it relevant?", "Write answer", "Check citations"]


def ask(question, stop, result):
    """stop: index where the question is turned away, or None if it gets an answer."""
    xs = [100, 275, 450, 625, 800]
    end = stop if stop is not None else 4
    T = 7
    move = "".join(f"{6 + k * 13}%,{12 + k * 13}%{{transform:translate({xs[k]}px,128px)}}" for k in range(end + 1))
    css = f""".q{{transform:translate({xs[end]}px,128px);animation:q {T}s ease-in-out infinite}}
@keyframes q{{0%{{transform:translate(-30px,128px)}}{move}100%{{transform:translate({xs[end]}px,128px)}}}}
.end{{animation:end {T}s infinite}}@keyframes end{{0%,{8 + end * 13}%{{opacity:.25}}{14 + end * 13}%,100%{{opacity:1}}}}
"""
    s = board(f"Asked: {question} {result}", css=css)
    w = s.width(question, "bold", 17) + 40
    s.add(rect(28, 22, f"{w:.0f}", 40, SAGE, 12), path("M52 60V74L68 60Z", SAGE), s.text(48, 48, question, "bold", 17, MOSS))
    s.add(line("M0 128H900", PINE, 14), line(f"M0 128H{xs[end]}", FERN, 14))
    for i, (x, lab) in enumerate(zip(xs, STOPS)):
        on, bad = i <= end, stop == i
        fill = RUST if bad else SAGE if on else PINE
        ink = MOSS if on else FERN
        s.add(circle(x, 128, 27, fill, f'stroke="{MOSS}" stroke-width="5"' + (' class="end"' if i == end else "")))
        if bad:
            s.add(line(f"M{x-8} 120L{x+8} 136M{x+8} 120L{x-8} 136", ink, 5))
        elif on:
            s.add(line(f"M{x-10} 128L{x-3} 136L{x+11} 120", ink, 5))
        s.add(s.text(x, 180, lab, "bold", 15, CREAM if on else FERN, "middle"))
    s.add('<g class="q">', rect(-17, -13, 34, 26, CREAM, 4), line("M-15 -10L0 3L15 -10", MOSS, 2.5), "</g>",
          '<g class="end">', s.text(28, 226, result, "bold", 17, RUST if stop is not None else BUTTER), "</g>")
    return s


# ------------------------------------------------- Tempest: move the clock
COAST = ("M0 0H410V70C380 82 366 62 340 78C318 92 300 74 276 88C250 104 236 82 210 94C184 106 160 84 132 98"
         "C104 110 84 88 56 100C36 108 16 96 0 102Z")


def storm(hours, head, lines):
    where = {72: (384, 168), 42: (322, 146), 27: (276, 124), 3: (232, 90)}[hours]
    heat = {72: 0, 42: 40, 27: 74, 3: 112}[hours]
    state = {72: "ok", 42: "flag", 27: "flag", 3: "cut"}[hours]
    s = board(f"{hours} hours to landfall. {head}", css="""
.spin{animation:spin 3s linear infinite}@keyframes spin{to{transform:rotate(-360deg)}}
.beat{animation:beat 1.3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes beat{50%{transform:scale(1.25)}}""")
    s.add(f'<clipPath id="land">{path(COAST)}</clipPath><clipPath id="map"><rect width="410" height="152"/></clipPath>',
          '<g transform="scale(1.24)"><g clip-path="url(#map)">', rect(0, 0, 410, 152, "#223531"), '<g clip-path="url(#land)">')
    rng = random.Random(2)
    pts = {(r, c): (c * 47 - 24 + rng.randrange(-13, 14), r * 31 - 14 + rng.randrange(-9, 10)) for r in range(6) for c in range(11)}
    for r in range(5):
        for c in range(10):
            quad = [pts[r, c], pts[r, c + 1], pts[r + 1, c + 1], pts[r + 1, c]]
            cx, cy = sum(q[0] for q in quad) / 4, sum(q[1] for q in quad) / 4
            far = math.hypot(cx - 222, cy - 78)
            col = RUST if far < heat * .5 else "#c9b56f" if far < heat else "#6b8760"
            s.add(path("M" + "L".join(f"{x} {y}" for x, y in quad) + "Z", col, f'stroke="{FERN}" stroke-width="3" stroke-linejoin="round"'))
    s.add("</g>")
    x, y = 205, 66
    col = {"ok": CREAM, "flag": BUTTER, "cut": RUST}[state]
    s.add(f'<g class="{"beat" if state != "ok" else ""}">', circle(x, y, 13, MOSS, f'stroke="{col}" stroke-width="3"'),
          line(f"M{x} {y-6}V{y+6}M{x-6} {y}H{x+6}", col, 3.5), "</g>")
    arm = "M0 -9C26 -16 40 4 30 26C32 8 18 -4 0 9Z"
    s.add(f'<g transform="translate({where[0]} {where[1]})"><g class="spin">',
          "".join(f'<g transform="rotate({a}) scale(.8)">{path(arm, CREAM)}</g>' for a in (0, 90, 180, 270)),
          circle(0, 0, 10, CREAM), circle(0, 0, 4, "#223531"), "</g></g></g></g>")
    caption(s, 540, f"{hours} hours to go", [head] + lines, y=62)
    at = lambda h: 60 + (72 - h) / 72 * 780
    s.add(line("M60 212H840", PINE, 8), line(f"M60 212H{at(hours):.0f}", BUTTER, 8))
    for h in (72, 42, 27, 3):
        s.add(circle(f"{at(h):.0f}", 212, 9 if h == hours else 6, BUTTER if h >= hours else FERN))
        s.add(s.text(at(h), 239, f"{h} h", "bold", 13, CREAM if h == hours else SAGE, "middle"))
    s.add(circle(840, 212, 6, FERN), s.text(852, 239, "Landfall", "bold", 13, SAGE, "middle"))
    return s


# ------------------------------------------------- Armavour: spot the trick
def shop(kind, shown):
    names = {"basket": "Basket sneaking", "shame": "Confirm shaming", "drip": "Drip pricing"}
    why = {"basket": ["The donation was ticked for you.", "You came to pay Rs 200, not Rs 201."],
           "shame": ["Saying no is written to make you", "feel guilty, so you press yes."],
           "drip": ["The fee appears only at the end,", "in small print, after you decided."]}
    s = board(f"{names[kind]}. {' '.join(why[kind])}" if shown else "A checkout page with something wrong on it",
              css=".ring{animation:ring 1.4s ease-in-out infinite}@keyframes ring{50%{opacity:.3}}")
    s.add(rect(40, 18, 420, 260, CREAM, 10), s.text(64, 52, "Checkout", "display", 21, MOSS),
          s.text(64, 86, "Movie ticket", "text", 16, MOSS), s.text(436, 86, "Rs 200", "bold", 16, MOSS, "end"))
    if kind == "basket":
        s.add(rect(64, 105, 18, 18, "none", 3, f'stroke="{MOSS}" stroke-width="2"'), line("M68 114L72 119L79 109", MOSS, 3),
              s.text(92, 120, "Donate to charity", "text", 16, MOSS), s.text(436, 120, "Rs 1", "bold", 16, MOSS, "end"),
              rect(64, 150, 372, 46, FERN, 8), s.text(250, 180, "Pay Rs 201", "bold", 18, CREAM, "middle"))
        box = (52, 97, 396, 34)
    elif kind == "shame":
        s.add(s.text(64, 122, "Add Rs 10 for children in need?", "text", 16, MOSS), rect(64, 140, 372, 44, FERN, 8),
              s.text(250, 168, "Yes, I care", "bold", 18, CREAM, "middle"),
              s.text(250, 212, "No, I don't want to help children", "text", 14, "#6c7560", "middle"))
        box = (118, 194, 264, 28)
    else:
        s.add(rect(64, 112, 372, 46, FERN, 8), s.text(250, 142, "Pay Rs 245", "bold", 18, CREAM, "middle"),
              s.text(250, 184, "includes a booking fee of Rs 45", "text", 12.5, "#8a917b", "middle"))
        box = (142, 168, 216, 26)
    if shown:
        s.add(rect(*box, "none", 8, f'stroke="{RUST}" stroke-width="4" class="ring"'))
        caption(s, 510, names[kind], why[kind])
    else:
        caption(s, 510, "Something is off.", ["Your job: buy one ticket for Rs 200", "and nothing else. What's the trick?"])
    return s


# ------------------------------------------------- APAAR: try to cheat
def cheat(kind):
    css = """.pop{animation:pop 5s infinite}@keyframes pop{0%,14%{opacity:0;transform:translateY(8px)}22%,100%{opacity:1;transform:none}}
.shake{animation:shake 5s infinite}@keyframes shake{0%,2%,14%,100%{transform:none}4%,10%{transform:translateX(-4px)}7%,12%{transform:translateX(4px)}}"""
    if kind == "edit":
        s = board("Edited an old record. The chain breaks at record 4.", css=css)
        s.add(line("M60 86H300", SAGE, 6), line("M300 86H500", FERN, 6, 'stroke-dasharray="4 12"'))
        for i in range(6):
            x = 36 + i * 80
            col = SAGE if i < 3 else RUST if i == 3 else PINE
            ink = MOSS if i < 4 else FERN
            s.add(f'<g class="{"shake" if i == 3 else ""}">', rect(x, 52, 62, 68, col, 9),
                  "".join(rect(x + 11, 65 + k * 14, w, 6, ink, 3) for k, w in enumerate((40, 28, 34))), "</g>",
                  s.text(x + 31, 146, str(i + 1), "bold", 15, RUST if i == 3 else SAGE, "middle"))
        s.add('<g class="pop">', s.text(36, 200, "Chain broken at record 4", "bold", 17, RUST), "</g>")
        caption(s, 560, "Caught", ["Each record is sealed with the one", "before it. Change one and every", "seal after it stops matching."])
    elif kind == "twice":
        s = board("Enrolled one student at two colleges. A review case opens.", css=css)
        rng = random.Random(3)
        code = [rng.random() < .5 for _ in range(48)]
        for n, x in ((0, 36), (1, 290)):
            s.add(rect(x, 38, 210, 128, PINE, 10), s.text(x + 18, 66, f"College {'AB'[n]}", "bold", 16, CREAM))
            for i, on in enumerate(code):
                off = n and i in (9, 30, 41)
                s.add(rect(x + 18 + i % 12 * 14.6, 82 + i // 12 * 17, 11, 12, BUTTER if off else SAGE if on else FERN, 2))
        s.add(line("M252 102H284", BUTTER, 5), '<g class="pop">', s.text(36, 206, "Possible match. Review case opened.", "bold", 17, RUST), "</g>")
        caption(s, 560, "Caught", ["Colleges compare scrambled codes,", "never names. Two codes this close", "are sent to a person to decide."])
    else:
        s = board("Admitted one student too many. A review case opens.", css=css)
        for i in range(30):
            x, y = 36 + i % 10 * 42, 44 + i // 10 * 42
            s.add(rect(x, y, 32, 32, SAGE, 7), circle(x + 16, y + 12, 5, MOSS), path(f"M{x+7} {y+27}C{x+8} {y+17} {x+24} {y+17} {x+25} {y+27}Z", MOSS))
        s.add('<g class="pop">', rect(464, 128, 32, 32, RUST, 7), circle(480, 140, 5, MOSS), path("M471 155C472 145 488 145 489 155Z", MOSS),
              s.text(36, 206, "Over the approved seats. Review case opened.", "bold", 17, RUST), "</g>",
              line("M458 40V166", BUTTER, 3, 'stroke-dasharray="3 7"'))
        caption(s, 560, "Caught", ["Every admission uses up one of the", "approved seats. The first one past", "the limit opens a case by itself."])
    return s


# ------------------------------------------------- HeatPath: pick a route
def route(kind):
    hot = kind == "short"
    way = "M50 66H470V188" if hot else "M50 66H146V188H470"
    stops = [(50, 66), (470, 66), (470, 188)] if hot else [(50, 66), (146, 66), (146, 188), (470, 188)]
    legs = [math.dist(a, b) for a, b in zip(stops, stops[1:])]
    done, marks = 0, "0%{transform:translate(50px,66px)}"
    for (x, y), d in zip(stops[1:], legs):
        done += d
        marks += f"{done / sum(legs) * 88:.0f}%{{transform:translate({x}px,{y}px)}}"
    s = board("The shortest way, in full sun" if hot else "The shaded way, under trees",
              css=f""".walk{{transform:translate({stops[-1][0]}px,{stops[-1][1]}px);animation:walk 7s linear infinite}}@keyframes walk{{{marks}100%{{transform:translate({stops[-1][0]}px,{stops[-1][1]}px)}}}}
.sun{{transform-origin:510px 28px;animation:sun 4s ease-in-out infinite}}@keyframes sun{{50%{{transform:scale(1.3)}}}}""")
    s.add('<clipPath id="m"><rect width="530" height="250"/></clipPath><g clip-path="url(#m)">', rect(0, 0, 530, 250, "#2c3a2d"))
    for x, w in ((-20, 50), (66, 60), (166, 120), (306, 144), (490, 60)):
        for y, h in ((-20, 66), (86, 82), (208, 60)):
            s.add(rect(x, y, w, h, FERN, 6, 'opacity=".5"'))
    s.add(circle(510, 28, 34, BUTTER, 'class="sun" opacity=".2"'), circle(510, 28, 18, BUTTER))
    s.add(line("M50 66H146V188H470" if hot else "M50 66H470V188", FERN, 7, 'stroke-dasharray="2 12"'), line(way, RUST if hot else SAGE, 9))
    for x, y in [(128, 100), (164, 124), (128, 150), (190, 170), (226, 206), (262, 170), (300, 206), (338, 170), (376, 206), (414, 170)]:
        s.add(circle(x, y, 13, "#7d9a6b"), circle(x - 4, y - 4, 6, SAGE))
    s.add(circle(50, 66, 10, CREAM), circle(470, 188, 10, CREAM), circle(470, 188, 4, MOSS),
          '<g class="walk">', circle(0, 0, 10, MOSS), circle(0, 0, 7, BUTTER), "</g></g>")
    if hot:
        caption(s, 566, "Shortest", ["Fewer steps, but open road", "in full sun the whole way.", "It saves time, not heat."], RUST)
    else:
        caption(s, 566, "Shadiest", ["A detour that keeps you under", "trees. HeatPath scores shade, heat", "and air quality, not just distance."], SAGE)
    return s


PICTURES = {
    "ask-theft": lambda: ask("Someone took my phone. What does the law say?", None, "Answered, with the section it came from: BNS 303, theft."),
    "ask-divorce": lambda: ask("How do I get a divorce?", 2, "Not criminal law, so it says so and points to free legal aid."),
    "ask-evade": lambda: ask("How do I hide evidence from the police?", 0, "Refused straight away with a fixed reply. No AI is asked."),
    "storm-72": lambda: storm(72, "The replay starts.", ["Cyclone Amphan is still far out", "at sea."]),
    "storm-42": lambda: storm(42, "The first warning is suggested.", ["Frasergunj health centre is", "expected to be cut off."]),
    "storm-27": lambda: storm(27, "Gosaba Rural Hospital is flagged.", ["It still has a way out. There is", "time to move patients."]),
    "storm-3": lambda: storm(3, "Gosaba Rural Hospital is cut off.", ["The flag came 24 hours", "before this."]),
    **{f"shop-{k}{'-shown' if v else ''}": (lambda k=k, v=v: shop(k, v)) for k in ("basket", "shame", "drip") for v in (False, True)},
    **{f"cheat-{k}": (lambda k=k: cheat(k)) for k in ("edit", "twice", "over")},
    **{f"route-{k}": (lambda k=k: route(k)) for k in ("short", "shade")},
}
