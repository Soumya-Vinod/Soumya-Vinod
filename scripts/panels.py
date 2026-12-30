"""One panel for each project: what it does, how it works, and the bars you click to try it."""
from art import day
from figures import FIGURES
from svgkit import Svg, line, rect
from theme import BACK, DEEP, GOLD, LINE, PANEL, QUIET, SOFT, TEXT


def icon(name, c):
    """Line icons on a 24 px grid, centred on 0,0."""
    d = {
        "ask": "M-10 -8H10V5H0L-6 11V5H-10ZM-5 -2H5",
        "shield": "M0 -11L9 -7V0C9 6 4 10 0 11C-4 10 -9 6 -9 0V-7ZM-4 0L-1 3L4 -3",
        "search": "M-2 -10A8 8 0 1 0 -2 6A8 8 0 1 0 -2 -10M4 4L11 11",
        "gate": "M-11 -9H11L3 1V10L-3 7V1Z",
        "paper": "M-8 -11H4L8 -7V11H-8ZM-4 -4H4M-4 1H1M-4 6L-1 8L4 3",
        "storm": "M3 0A3 3 0 1 1 -3 0A3 3 0 1 1 3 0M0 -7C6 -11 11 -8 11 -8M7 0C11 6 8 11 8 11M0 7C-6 11 -11 8 -11 8M-7 0C-11 -6 -8 -11 -8 -11",
        "wave": "M-11 -5C-7 -10 -4 0 0 -5C4 -10 7 0 11 -5M-11 4C-7 -1 -4 9 0 4C4 -1 7 9 11 4",
        "road": "M-9 11L-4 -11M9 11L4 -11M0 -9V-5M0 -1V3M0 7V11",
        "gauge": "M-10 7A11 11 0 1 1 10 7M0 4L6 -4M-2 5H2",
        "speaker": "M-10 -3H-5L6 -10V10L-5 3H-10ZM-6 3L-4 10M10 -3V3",
        "cart": "M-11 -9H-7L-4 4H7L10 -5H-6M-2 9H-1.900M5 9H5.100",
        "window": "M-11 -9H11V9H-11ZM-11 -4H11M-8 -6.500H-7.900M-5 -6.500H-4.900",
        "robot": "M-11 -9H11V9H-11ZM-6 -3L-2 1L-6 5M1 5H6",
        "eye": "M-11 0C-6 -8 6 -8 11 0C6 8 -6 8 -11 0ZM3 0A3 3 0 1 1 -3 0A3 3 0 1 1 3 0",
        "data": "M-9 -7C-9 -11 9 -11 9 -7C9 -3 -9 -3 -9 -7V7C-9 11 9 11 9 7V-7M-9 0C-9 4 9 4 9 0",
        "upload": "M0 6V-9M-6 -4L0 -10L6 -4M-10 4V10H10V4",
        "list": "M-10 -7L-8 -5L-5 -9M-1 -7H10M-10 1L-8 3L-5 -1M-1 1H10M-10 9L-8 11L-5 7M-1 9H10",
        "match": "M-11 -9H-2V0H-11ZM2 0H11V9H2ZM-6 4V8H-2M6 -4V-8H2",
        "person": "M4 -6A4 4 0 1 1 -4 -6A4 4 0 1 1 4 -6M-9 10C-9 0 9 0 9 10",
        "chain": "M-2 -4H-7C-12 -4 -12 4 -7 4H-2M2 -4H7C12 -4 12 4 7 4H2M-4 0H4",
        "pin": "M0 11C-6 3 -8 0 -8 -4C-8 -14 8 -14 8 -4C8 0 6 3 0 11M2 -4A2 2 0 1 1 -2 -4A2 2 0 1 1 2 -4",
        "tree": "M0 11V0M0 3C-12 5 -12 -6 -6 -6C-6 -13 6 -13 6 -6C12 -6 12 5 0 3",
        "sun": "M4 0A4 4 0 1 1 -4 0A4 4 0 1 1 4 0M0 -11V-8M0 8V11M-11 0H-8M8 0H11M-8 -8L-6 -6M6 6L8 8M8 -8L6 -6M-6 6L-8 8",
        "route": "M-8 9A2 2 0 1 0 -8 8.900M-5 9H4C10 9 10 1 4 1H-3C-9 1 -9 -8 -3 -8H5M10 -8A2 2 0 1 0 10 -7.900",
        "lock": "M-8 -1H8V11H-8ZM-5 -1V-5C-5 -12 5 -12 5 -5V-1M0 4V6",
        "clock": "M10 0A10 10 0 1 1 -10 0A10 10 0 1 1 10 0M0 -6V0L4 3",
        "info": "M10 0A10 10 0 1 1 -10 0A10 10 0 1 1 10 0M0 -1V5M0 -5V-4.900",
    }[name]
    return line(d, c, 1.6)


PROJECTS = {
    "caseiq": dict(repo="Soumya-Vinod/CaseIQ", title="CaseIQ", words=["Answers Indian criminal law questions", "from the Acts, and cites the section."], note="Runner-up, Prakalp Pradarshanam 2026",
                   part="Backend and retrieval, team of three",
                   flow=[("ask", "Question", "in plain words"), ("shield", "Safety check", "comes first"), ("search", "Find the law", "meaning + keywords"),
                         ("gate", "Relevant?", "if not, it says so"), ("paper", "Answer", "citations checked")],
                   tools=["FastAPI", "PostgreSQL", "pgvector", "Groq", "React", "TypeScript"]),
    "tempest": dict(repo="Soumya-Vinod/Tempest", title="Tempest", words=["Shows which roads and hospitals a", "cyclone will cut off, before it lands."], note="Built for Code for Communities 2.0",
                    part="Impact, risk, advisories, team of two",
                    flow=[("storm", "Storm track", "Cyclone Amphan"), ("wave", "Hazard", "wind, surge, flood"), ("road", "Impact", "roads, hospitals"),
                          ("gauge", "Risk", "for every block"), ("speaker", "Warning", "a person approves")],
                    tools=["FastAPI", "GeoPandas", "Earth Engine", "Gemini", "React", "MapLibre"]),
    "armavour": dict(repo="Soumya-Vinod/Armavour", title="Armavour", words=["Tests whether AI shopping agents get", "fooled by illegal dark patterns."], note="English, Hindi and Hinglish",
                     part="Test sites, legal spec, analysis, paper",
                     flow=[("cart", "Task", "buy one thing"), ("window", "Test shop", "one trick inside"), ("robot", "AI agent", "clicks and types"),
                           ("eye", "Judge", "was it fooled?"), ("data", "Result", "one row per try")],
                     tools=["React", "TypeScript", "Playwright", "Python", "PostgreSQL"]),
    "apaar": dict(repo="Soumya-Vinod/apaar-integrity-platform", title="APAAR Integrity Platform", words=["Catches over-admission and duplicate", "students across colleges."], note="Smart India Hackathon 2026",
                  part="Backend, database, API contracts",
                  flow=[("upload", "Upload", "CSV or Excel"), ("list", "Validate", "seats and dates"), ("match", "Blind Match", "no names shared"),
                        ("person", "Review", "a person decides"), ("chain", "Audit log", "every step sealed")],
                  tools=["FastAPI", "Supabase", "scikit-learn", "React", "TypeScript"]),
    "heatpath": dict(repo="chinmay161/HeatPath", title="HeatPath", words=["Walking routes that pick the shade", "over the shortest road."], note="Made with @chinmay161",
                     part="The Expo / React Native app",
                     flow=[("pin", "Start and end", "pick two places"), ("tree", "Shade", "from map data"), ("sun", "Heat and air", "live conditions"),
                           ("gauge", "Score", "each path"), ("route", "Route", "coloured by shade")],
                     tools=["React Native", "Expo", "FastAPI", "PostGIS", "OpenStreetMap"]),
}


def panel(key, repo=None):
    """repo: live facts from GitHub, or None."""
    p, T = PROJECTS[key], 10
    figure, figure_css = FIGURES[key]
    xs = [86 + i * 182 for i in range(5)]
    stops = "".join(f"{4+i*19}%,{12+i*19}%{{transform:translate({x}px,346px)}}" for i, x in enumerate(xs))
    css = f""".dot{{transform:translate({xs[4]}px,346px);animation:dot {T}s ease-in-out infinite}}
@keyframes dot{{0%{{transform:translate({xs[0]}px,346px);opacity:0}}3%{{opacity:1}}{stops}96%{{opacity:1}}100%{{transform:translate({xs[4]}px,346px);opacity:0}}}}
.lit{{opacity:0;animation:lit {T}s infinite}}@keyframes lit{{0%{{opacity:0}}4%,12%{{opacity:1}}20%,100%{{opacity:0}}}}
"""
    s = Svg(900, 440, f"{p['title']}: " + ", then ".join(f"{t.lower()} ({n})" for _, t, n in p["flow"]) + f". My part: {p['part']}.",
            "Built with " + ", ".join(p["tools"]), css + figure_css)
    s.add(rect(0, 0, 900, 440, BACK), f'<rect x=".5" y=".5" width="899" height="439" rx="5.5" fill="none" stroke="{LINE}" opacity=".7"/>')
    s.add(s.text(30, 50, p["title"], "display", 30, TEXT), s.text(870, 34, p["note"], "text", 14.5, GOLD, "end"))
    if repo:
        n = repo["commits"]
        s.add(s.text(870, 56, f"{n:,} commit{'' if n == 1 else 's'}, latest {day(repo['latest'])}"
                     + (f", {repo['stars']:,} star{'' if repo['stars'] == 1 else 's'}" if repo["stars"] else ""), "text", 14.5, QUIET, "end"))
    s.add(line("M30 74H870", LINE, 1), '<clipPath id="fig"><rect width="410" height="178" rx="3"/></clipPath><g transform="translate(30 96)"><g clip-path="url(#fig)">',
          rect(0, 0, 410, 178, DEEP))
    figure(s)
    s.add("</g></g>")
    for i, w in enumerate(p["words"]):
        s.add(s.text(474, 116 + i * 28, w, "display", 21, TEXT))
    s.add(s.text(474, 182, "My part", "text", 14, QUIET), s.text(474, 202, p["part"], "text", 16, SOFT), s.text(474, 234, "Built with", "text", 14, QUIET))
    rows, row = [], ""
    for t in p["tools"]:
        longer = f"{row}, {t}" if row else t
        if s.width(longer, "text", 16) > 390:
            rows.append(row + ",")
            longer = t
        row = longer
    for i, r in enumerate(rows + [row]):
        s.add(s.text(474, 254 + i * 20, r, "text", 16, SOFT))
    # how it works
    s.add(line(f"M{xs[0]} 346H{xs[4]}", LINE, 1.2))
    for i, (x, (ic, top, sub)) in enumerate(zip(xs, p["flow"])):
        s.add(f'<g transform="translate({x} 346)">', rect(-23, -23, 46, 46, BACK, 4, f'stroke="{LINE}" stroke-width="1.2"'), icon(ic, QUIET),
              f'<g class="lit" style="animation-delay:{i*.19*T:.2f}s">', rect(-23, -23, 46, 46, PANEL, 4, f'stroke="{GOLD}" stroke-width="1.5"'), icon(ic, GOLD), "</g></g>",
              s.text(x, 393, top, "bold", 15.5, TEXT, "middle"), s.text(x, 413, sub, "text", 14, QUIET, "middle"))
    s.add('<g class="dot">', rect(-23, 25, 46, 2, GOLD, 1), "</g>")
    return s


def bar(label, ic, hint="Open"):
    """Something to click: opens the picture under it."""
    s = Svg(870, 50, label)
    w = s.width(hint, "bold", 15)
    s.add(rect(0, 0, 870, 50, PANEL), f'<rect x=".75" y=".75" width="868.5" height="48.5" rx="5.5" fill="none" stroke="{LINE}" stroke-width="1.5"/>',
          f'<g transform="translate(30 25) scale(.85)">{icon(ic, GOLD)}</g>', s.text(58, 30.5, label, "text", 17, TEXT),
          s.text(828 - w, 30.5, hint, "bold", 15, GOLD), line("M837 23L842 28L847 23", GOLD, 1.6))
    return s


BARS = {
    "caseiq": [("ask-theft", "Ask: someone took my phone. What does the law say?", "ask", "Ask"), ("ask-divorce", "Ask: how do I get a divorce?", "ask", "Ask"),
               ("ask-evade", "Ask: how do I hide evidence from the police?", "ask", "Ask")],
    "tempest": [("storm-72", "72 hours to landfall", "clock", "Go"), ("storm-42", "42 hours to landfall", "clock", "Go"),
                ("storm-27", "27 hours to landfall", "clock", "Go"), ("storm-3", "3 hours to landfall", "clock", "Go")],
    "armavour": [("shop-basket", "Shop 1: can you spot the trick?", "cart", "Play"), ("shop-shame", "Shop 2: can you spot the trick?", "cart", "Play"),
                 ("shop-drip", "Shop 3: can you spot the trick?", "cart", "Play")],
    "apaar": [("cheat-edit", "Cheat 1: quietly edit an old record", "lock", "Try it"), ("cheat-twice", "Cheat 2: enrol one student at two colleges", "person", "Try it"),
              ("cheat-over", "Cheat 3: admit one student too many", "upload", "Try it")],
    "heatpath": [("route-short", "Take the shortest way", "route", "Walk"), ("route-shade", "Take the shaded way", "tree", "Walk")],
}


def pictures(facts):
    """facts: project key -> live repo facts."""
    out = {}
    for key in PROJECTS:
        out[f"panel-{key}"] = panel(key, facts.get(key))
        out[f"bar-about-{key}"] = bar("How it works, in words", "info", "Read")
        for pic, label, ic, hint in BARS[key]:
            out[f"bar-{pic}"] = bar(label, ic, hint)
    out["bar-reveal"] = bar("Show me the trick", "eye", "Reveal")
    return out
