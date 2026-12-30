"""Pictures for the parts of the README you can open: each one is the result of a choice."""
import math
import random

from figures import SHORE, rings, streets
from svgkit import Svg, circle, line, path, rect
from theme import ALERT, BACK, DEEP, GOLD, LINE, PANEL, QUIET, SOFT, TEXT

W, H = 900, 250


def board(title, desc="", css=""):
    s = Svg(W, H, title, desc, css)
    s.add(rect(0, 0, W, H, BACK), f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="5.5" fill="none" stroke="{LINE}" opacity=".7"/>')
    return s


def caption(s, x, head, lines, colour=GOLD, y=92):
    s.add(s.text(x, y, head, "display", 26, colour))
    for i, l in enumerate(lines):
        s.add(s.text(x, y + 34 + i * 24, l, "text", 16.5, SOFT))


# ------------------------------------------------- CaseIQ: ask it something
STOPS = ["Safety check", "Find the law", "Is it relevant?", "Write answer", "Check citations"]


def ask(question, stop, result):
    """stop: index where the question is turned away, or None if it gets an answer."""
    xs = [80, 265, 450, 635, 820]
    end, T = stop if stop is not None else 4, 8
    finish = ALERT if stop is not None else GOLD
    css = f""".run{{transform-origin:0 0;animation:run {T}s ease-in-out infinite}}@keyframes run{{0%,4%{{transform:scaleX(0)}}{12 + end * 12}%,100%{{transform:scaleX(1)}}}}
.end{{animation:end {T}s infinite}}@keyframes end{{0%,{12 + end * 12}%{{opacity:0}}{18 + end * 12}%,100%{{opacity:1}}}}
"""
    s = board(f"Asked: {question} {result}", css=css)
    s.add(s.text(30, 52, question, "display", 23, TEXT), line("M0 128H900", LINE, 1.2), f'<g class="run">{rect(0, 127, xs[end], 2, finish)}</g>')
    for i, (x, lab) in enumerate(zip(xs, STOPS)):
        on = i <= end
        s.add(circle(x, 128, 7, BACK, f'stroke="{QUIET if on else LINE}" stroke-width="1.5"'))
        if i < end:
            s.add(circle(x, 128, 3, QUIET))
        elif i == end:
            s.add('<g class="end">', circle(x, 128, 7, finish), circle(x, 128, 13, "none", f'stroke="{finish}" stroke-width="1.2" opacity=".6"'), "</g>")
        s.add(s.text(x, 166, lab, "bold" if on else "text", 15.5, TEXT if on else LINE, "middle"))
    s.add('<g class="end">', s.text(30, 218, result, "text", 17.5, finish), "</g>")
    return s


# ------------------------------------------------- Tempest: move the clock
def storm(hours, head, lines):
    where = {72: (392, 150), 42: (334, 134), 27: (278, 116), 3: (222, 78)}[hours]
    reach = {72: 0, 42: 34, 27: 58, 3: 92}[hours]
    state = {72: SOFT, 42: GOLD, 27: GOLD, 3: ALERT}[hours]
    s = board(f"{hours} hours to landfall. {head}", css="""
.turn{animation:turn 16s linear infinite}@keyframes turn{to{transform:rotate(-360deg)}}
.beat{animation:beat 2.6s ease-out infinite;transform-box:fill-box;transform-origin:center}@keyframes beat{0%{transform:scale(.6);opacity:.9}100%{transform:scale(1.7);opacity:0}}""")
    s.add('<clipPath id="map"><rect width="410" height="152"/></clipPath><clipPath id="land">', path(SHORE + "V0H0Z"), "</clipPath>",
          '<g transform="scale(1.24)"><g clip-path="url(#map)">', rect(0, 0, 410, 152, DEEP), '<g clip-path="url(#land)">', rect(0, 0, 410, 90, PANEL),
          line("".join(f"M{x} 0L{x-60} 90" for x in range(20, 500, 14)), LINE, .8, 'opacity=".6"'))
    if reach:
        for k, o in ((1, .22), (.66, .3), (.36, .42)):
            s.add(circle(212, 56, reach * k, ALERT if hours == 3 else GOLD, f'opacity="{o}"'))
    s.add("</g>", line(SHORE, SOFT, 1.3), line("M392 150C356 142 318 130 278 116C250 104 232 90 222 78", GOLD, 1, 'stroke-dasharray="2 6"'))
    if hours != 72:
        s.add(circle(205, 46, 11, "none", f'stroke="{state}" stroke-width="1.2" class="beat"'))
    s.add(circle(205, 46, 5, BACK, f'stroke="{state}" stroke-width="2"'),
          f'<g transform="translate({where[0]} {where[1]})"><g class="turn">{rings(.9)}</g></g></g></g>')
    caption(s, 540, f"{hours} hours to go", [head] + lines, y=60)
    at = lambda h: 40 + (72 - h) / 72 * 820
    s.add(line("M40 211H860", LINE, 1.2), line(f"M40 211H{at(hours):.0f}", GOLD, 2))
    for h in (72, 42, 27, 3):
        here = h == hours
        s.add(circle(f"{at(h):.0f}", 211, 6 if here else 4, GOLD if here else BACK, f'stroke="{GOLD if h >= hours else LINE}" stroke-width="1.5"'),
              s.text(at(h) - (14 if h == 3 else 0), 238, f"{h} h", "bold" if here else "text", 13.5, TEXT if here else QUIET, "middle"))
    s.add(circle(860, 211, 4, BACK, f'stroke="{LINE}" stroke-width="1.5"'), s.text(888, 238, "Landfall", "text", 13.5, QUIET, "end"))
    return s


# ------------------------------------------------- Armavour: spot the trick
def shop(kind, shown):
    names = {"basket": "Basket sneaking", "shame": "Confirm shaming", "drip": "Drip pricing"}
    why = {"basket": ["The donation was ticked for you.", "You came to pay Rs 200, not Rs 201."],
           "shame": ["Saying no is written to make you", "feel guilty, so you press yes."],
           "drip": ["The fee appears only at the end,", "in small print, after you decided."]}
    s = board(f"{names[kind]}. {' '.join(why[kind])}" if shown else "A checkout page with something wrong on it",
              css=".ring{animation:ring 2.6s ease-in-out infinite}@keyframes ring{50%{opacity:.45}}")
    s.add(rect(40, 22, 420, 260, PANEL, 5, f'stroke="{LINE}" stroke-width="1.2"'), s.text(64, 52, "Checkout", "display", 21, TEXT),
          s.text(64, 86, "Movie ticket", "text", 16, TEXT), s.text(436, 86, "Rs 200", "bold", 16, TEXT, "end"))
    if kind == "basket":
        s.add(rect(64, 105, 18, 18, "none", 3, f'stroke="{QUIET}" stroke-width="1.5"'), line("M68 114L72 119L79 109", GOLD, 2),
              s.text(92, 120, "Donate to charity", "text", 16, TEXT), s.text(436, 120, "Rs 1", "bold", 16, TEXT, "end"),
              rect(64, 150, 372, 46, LINE, 4), s.text(250, 180, "Pay Rs 201", "bold", 18, TEXT, "middle"))
        box = (52, 97, 396, 34)
    elif kind == "shame":
        s.add(s.text(64, 122, "Add Rs 10 for children in need?", "text", 16, TEXT), rect(64, 140, 372, 44, LINE, 4),
              s.text(250, 168, "Yes, I care", "bold", 18, TEXT, "middle"),
              s.text(250, 212, "No, I don't want to help children", "text", 14, QUIET, "middle"))
        box = (118, 194, 264, 28)
    else:
        s.add(rect(64, 112, 372, 46, LINE, 4), s.text(250, 142, "Pay Rs 245", "bold", 18, TEXT, "middle"),
              s.text(250, 184, "includes a booking fee of Rs 45", "text", 13.5, QUIET, "middle"))
        box = (142, 168, 216, 26)
    if shown:
        s.add(rect(*box, "none", 4, f'stroke="{ALERT}" stroke-width="2" class="ring"'))
        caption(s, 510, names[kind], why[kind])
    else:
        caption(s, 510, "Something is off.", ["Your job: buy one ticket for Rs 200", "and nothing else. What's the trick?"])
    return s


# ------------------------------------------------- APAAR: try to cheat
def cheat(kind):
    css = """.pop{animation:pop 7s infinite}@keyframes pop{0%,12%{opacity:0}20%,100%{opacity:1}}"""
    if kind == "edit":
        s = board("Edited an old record. The chain breaks at record 4.", css=css)
        for i, h in enumerate(["7f3a", "c41e", "09bd", "1d06", "52a7", "b93f"]):
            x = 30 + i * 80
            c = QUIET if i < 3 else ALERT if i == 3 else LINE
            if i:
                s.add(line(f"M{x-18} 86H{x}", LINE, 1.2, 'stroke-dasharray="2 5"' if i > 3 else ""))
            s.add(rect(x, 52, 62, 68, PANEL, 3, f'stroke="{c if i >= 3 else LINE}" stroke-width="1.5"'), s.text(x + 9, 71, f"No. {i+1}", "text", 12.5, QUIET if i < 4 else LINE),
                  line(f"M{x+9} 82H{x+50}M{x+9} 90H{x+38}", LINE, 1.2), s.text(x + 9, 111, h, "bold", 14, GOLD if i < 3 else c))
        s.add('<g class="pop">', line("M301 120V146", ALERT, 1.2), s.text(301, 168, "The seal on record 4 no longer matches", "text", 16, ALERT, "middle"), "</g>")
        caption(s, 560, "Caught", ["Each record is sealed with the one", "before it. Change one and every", "seal after it stops matching."])
    elif kind == "twice":
        s = board("Enrolled one student at two colleges. A review case opens.", css=css)
        rng = random.Random(3)
        code = [rng.random() < .5 for _ in range(60)]
        for n, x in ((0, 30), (1, 290)):
            s.add(s.text(x, 54, f"College {'AB'[n]}", "text", 15.5, QUIET))
            for i, on in enumerate(code):
                off = n and i in (9, 34, 47)
                s.add(rect(x + i % 12 * 18, 72 + i // 12 * 18, 14, 14, ALERT if off else QUIET if on else PANEL, 1, 'opacity=".85"'))
        s.add(line("M254 114H282", GOLD, 1.5), '<g class="pop">', s.text(30, 206, "57 of 60 marks agree. Review case opened.", "text", 16, ALERT), "</g>")
        caption(s, 560, "Caught", ["Colleges compare scrambled codes,", "never names. Two codes this close", "are sent to a person to decide."])
    else:
        s = board("Admitted one student too many. A review case opens.", css=css)
        s.add(s.text(30, 54, "Approved seats", "text", 15.5, QUIET))
        for i in range(60):
            s.add(rect(30 + i % 20 * 22, 72 + i // 20 * 24, 16, 18, QUIET, 1, 'opacity=".8"'))
        s.add(line("M474 62V148", GOLD, 1.2, 'stroke-dasharray="2 5"'), '<g class="pop">', rect(484, 120, 16, 18, ALERT, 1),
              s.text(30, 190, "Student 61 for 60 seats. Review case opened.", "text", 16, ALERT), "</g>")
        caption(s, 560, "Caught", ["Every admission uses up one of the", "approved seats. The first one past", "the limit opens a case by itself."])
    return s


# ------------------------------------------------- HeatPath: pick a route
def route(kind):
    hot = kind == "short"
    stops = [(34, 68), (468, 68), (468, 188)] if hot else [(34, 68), (158, 68), (158, 188), (468, 188)]
    way = "M" + "L".join(f"{x} {y}" for x, y in stops)
    legs = [math.dist(a, b) for a, b in zip(stops, stops[1:])]
    done, marks = 0, "0%{transform:translate(34px,68px)}"
    for (x, y), d in zip(stops[1:], legs):
        done += d
        marks += f"{done / sum(legs) * 88:.0f}%{{transform:translate({x}px,{y}px)}}"
    end = f"translate({stops[-1][0]}px,{stops[-1][1]}px)"
    s = board("The shortest way, in full sun" if hot else "The shaded way, under trees",
              css=f".walk{{transform:{end};animation:walk 10s linear infinite}}@keyframes walk{{{marks}100%{{transform:{end}}}}}")
    colour = ALERT if hot else GOLD
    s.add('<clipPath id="m"><rect width="530" height="250"/></clipPath><g clip-path="url(#m)">', rect(0, 0, 530, 250, DEEP), streets(530, 250),
          rect(130, 68, 28, 120, "#48735a", 0, 'opacity=".3"'), rect(158, 160, 310, 28, "#48735a", 0, 'opacity=".3"'), s.text(313, 180, "tree cover", "text", 13.5, "#7ba488", "middle"))
    s.add(line("M34 68H158V188H468" if hot else "M34 68H468V188", QUIET, 1.3, 'stroke-dasharray="2 6"'), line(way, colour, 2.5),
          "".join(circle(x, y, 6, BACK, f'stroke="{TEXT}" stroke-width="2"') for x, y in ((34, 68), (468, 188))),
          '<g class="walk">', circle(0, 0, 10, colour, 'opacity=".3"'), circle(0, 0, 4.5, TEXT), "</g></g>")
    if hot:
        caption(s, 566, "Shortest", ["Fewer steps, but open road", "in full sun the whole way.", "It saves time, not heat."], ALERT)
    else:
        caption(s, 566, "Shadiest", ["A detour that keeps you under", "trees. HeatPath scores shade, heat", "and air quality, not just distance."])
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
