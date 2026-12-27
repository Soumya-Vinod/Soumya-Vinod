"""One panel for each project: what it does, how it works, and the bars you click to try it."""
from art import CARDS, day, line
from svgkit import BUTTER, CREAM, FERN, FUR, MOSS, PINE, RUST, SAGE, Svg, circle, rect

SEA = "#8fc0b0"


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
        "robot": "M-9 -5H9V9H-9ZM0 -5V-10M-4 1V2M4 1V2M-3 6H3M-12 0V4M12 0V4",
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
    return line(d, c, 2.2)


PROJECTS = {
    "caseiq": dict(card="caseiq", title="CaseIQ", accent=BUTTER, mark="paper", note="Runner-up, Prakalp Pradarshanam 2026",
                   part="Backend and retrieval, team of three",
                   flow=[("ask", "Question", "in plain words"), ("shield", "Safety check", "comes first"), ("search", "Find the law", "meaning + keywords"),
                         ("gate", "Relevant?", "if not, it says so"), ("paper", "Answer", "citations checked")],
                   tools=["FastAPI", "PostgreSQL", "pgvector", "Groq", "React", "TypeScript"]),
    "tempest": dict(card="tempest", title="Tempest", accent=SEA, mark="storm", note="Built for Code for Communities 2.0",
                    part="Impact, risk, advisories, team of two",
                    flow=[("storm", "Storm track", "Cyclone Amphan"), ("wave", "Hazard", "wind, surge, flood"), ("road", "Impact", "roads, hospitals"),
                          ("gauge", "Risk", "for every block"), ("speaker", "Warning", "a person approves")],
                    tools=["FastAPI", "GeoPandas", "Earth Engine", "Gemini", "React", "MapLibre"]),
    "armavour": dict(card="armavour", title="Armavour", accent=RUST, mark="eye", note="English, Hindi and Hinglish",
                     part="Test sites, legal spec, analysis, paper",
                     flow=[("cart", "Task", "buy one thing"), ("window", "Test shop", "one trick inside"), ("robot", "AI agent", "clicks and types"),
                           ("eye", "Judge", "was it fooled?"), ("data", "Result", "one row per try")],
                     tools=["React", "TypeScript", "Playwright", "Python", "PostgreSQL"]),
    "apaar": dict(card="apaar", title="APAAR Integrity Platform", accent=SAGE, mark="chain", note="Smart India Hackathon 2026",
                  part="Backend, database, API contracts",
                  flow=[("upload", "Upload", "CSV or Excel"), ("list", "Validate", "seats and dates"), ("match", "Blind Match", "no names shared"),
                        ("person", "Review", "a person decides"), ("chain", "Audit log", "every step sealed")],
                  tools=["FastAPI", "Supabase", "scikit-learn", "React", "TypeScript"]),
    "heatpath": dict(card="heatpath", title="HeatPath", accent=FUR, mark="sun", note="Made with @chinmay161",
                     part="The Expo / React Native app",
                     flow=[("pin", "Start and end", "pick two places"), ("tree", "Shade", "from map data"), ("sun", "Heat and air", "live conditions"),
                           ("gauge", "Score", "each path"), ("route", "Route", "coloured by shade")],
                     tools=["React Native", "Expo", "FastAPI", "PostGIS", "OpenStreetMap"]),
}


def panel(p, repo=None):
    """repo: live facts from GitHub, or None."""
    T, a = 8, p["accent"]
    xs = [94 + i * 178 for i in range(5)]
    css = f""".dash{{animation:dash 1s linear infinite}}@keyframes dash{{to{{stroke-dashoffset:-16}}}}
.dot{{transform:translate({xs[4]}px,342px);animation:dot {T}s ease-in-out infinite}}
@keyframes dot{{0%{{transform:translate({xs[0]}px,342px);opacity:0}}3%{{opacity:1}}{"".join(f"{4+i*19}%,{12+i*19}%{{transform:translate({x}px,342px)}}" for i, x in enumerate(xs))}96%{{opacity:1}}100%{{transform:translate({xs[4]}px,342px);opacity:0}}}}
.lit{{opacity:0;animation:lit {T}s infinite}}@keyframes lit{{0%{{opacity:0}}3%,13%{{opacity:1}}20%,100%{{opacity:0}}}}
.lift{{animation:lift {T}s infinite}}@keyframes lift{{0%,20%,100%{{transform:none}}5%,13%{{transform:translateY(-6px)}}}}
"""
    _, _, words, scene, scene_css = CARDS[p["card"]]
    s = Svg(900, 446, f"{p['title']}: " + ", then ".join(f"{t.lower()} ({n})" for _, t, n in p["flow"]) + f". My part: {p['part']}.",
            "Built with " + ", ".join(p["tools"]), css + scene_css)
    s.add(rect(0, 0, 900, 446, MOSS), rect(0, 0, 900, 78, PINE), rect(0, 0, 8, 78, a))
    s.add('<g transform="translate(52 39)">', circle(0, 0, 24, a), icon(p["mark"], MOSS), "</g>",
          s.text(90, 37, p["title"], "display", 26, CREAM), s.text(90, 61, f"My part: {p['part']}", "text", 15, "#d3dcc3"))
    s.add(s.text(872, 35, p["note"], "bold", 14.5, a, "end"))
    if repo:
        n = repo["commits"]
        s.add(s.text(872, 59, f"{n:,} commit{'' if n == 1 else 's'}, latest {day(repo['latest'])}"
                     + (f", {repo['stars']:,} star{'' if repo['stars'] == 1 else 's'}" if repo["stars"] else ""), "text", 14, "#d3dcc3", "end"))
    # the scene, and what the project does
    s.add('<clipPath id="sc"><rect width="410" height="178" rx="14"/></clipPath><g transform="translate(28 98)"><g clip-path="url(#sc)">',
          rect(0, 0, 410, 178, "#131a15"))
    scene(s)
    s.add("</g></g>")
    for i, w in enumerate(words):
        s.add(s.text(466, 128 + i * 27, w, "bold", 18.5, CREAM))
    x, y = 466, 184
    for t in p["tools"]:
        w = s.width(t, "bold", 13.5) + 38
        if x + w > 880:
            x, y = 466, y + 39
        s.add(rect(x, y, f"{w:.0f}", 30, PINE, 15), circle(x + 16, y + 15, 4, a), s.text(x + 27, y + 20, t, "bold", 13.5, CREAM))
        x += w + 9
    # how it works
    s.add(line(f"M{xs[0]} 342H{xs[4]}", FERN, 3), line(f"M{xs[0]} 342H{xs[4]}", a, 3, 'class="dash" stroke-dasharray="4 12"'),
          '<g class="dot">', circle(0, 0, 42, a, 'opacity=".22"'), "</g>")
    for i, (x, (ic, top, sub)) in enumerate(zip(xs, p["flow"])):
        at = f'style="animation-delay:{i*.19*T:.2f}s"'
        s.add(f'<g class="lift" {at}><g transform="translate({x} 342)">', rect(-31, -31, 62, 62, PINE, 16, f'stroke="{FERN}" stroke-width="2.5"'),
              f'<g transform="scale(1.25)">{icon(ic, CREAM)}</g>',
              f'<g class="lit" {at}>', rect(-31, -31, 62, 62, a, 16), f'<g transform="scale(1.25)">{icon(ic, MOSS)}</g></g></g></g>',
              s.text(x, 400, top, "bold", 16, CREAM, "middle"), s.text(x, 421, sub, "text", 13.5, SAGE, "middle"))
    return s


def bar(label, ic, accent, hint="Open"):
    """Something to click: opens the picture under it."""
    s = Svg(870, 56, label, css=""".go{animation:go 1.6s ease-in-out infinite}@keyframes go{50%{transform:translateY(3px)}}""")
    w = s.width(hint, "bold", 14) + 46
    s.add(rect(1.5, 1.5, 867, 53, PINE, 14, f'stroke="{FERN}" stroke-width="2"'),
          '<g transform="translate(34 28)">', circle(0, 0, 18, accent), f'<g transform="scale(.8)">{icon(ic, MOSS)}</g></g>',
          s.text(66, 34, label, "bold", 17, CREAM), rect(f"{856-w:.0f}", 13, f"{w:.0f}", 30, accent, 15),
          s.text(856 - w + 14, 33, hint, "bold", 14, MOSS), '<g class="go">', line("M833 25L839 31L845 25", MOSS, 2.6), "</g>")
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
    for key, p in PROJECTS.items():
        out[f"panel-{key}"] = panel(p, facts.get(key))
        out[f"bar-about-{key}"] = bar("How it works, in words", "info", p["accent"], "Read")
        for pic, label, ic, hint in BARS[key]:
            out[f"bar-{pic}"] = bar(label, ic, p["accent"], hint)
    out["bar-reveal"] = bar("Show me the trick", "eye", RUST, "Reveal")
    return out
