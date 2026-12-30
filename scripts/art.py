"""The banner, the bookshelf and the link buttons."""
import datetime as dt
import random

import theme
from svgkit import Svg, path, rect
from theme import BACK, BOOKS, DEEP, GOLD, LINE, PANEL, QUIET, TEXT, WOOD, mix

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
BLACK, WHITE = "#000000", "#ffffff"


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


# ---------------------------------------------------------------- books
def cloth():
    """Shading that makes a flat strip read as a rounded, cloth-bound spine."""
    out = []
    for i, c in enumerate(BOOKS):
        stops = [(0, mix(c, BLACK, .55)), (.1, mix(c, BLACK, .15)), (.3, mix(c, WHITE, .13)), (.55, c), (.86, mix(c, BLACK, .32)), (1, mix(c, BLACK, .68))]
        out.append(f'<linearGradient id="c{i}">' + "".join(f'<stop offset="{o}" stop-color="{k}"/>' for o, k in stops) + "</linearGradient>")
    gilt = [(0, mix(GOLD, BLACK, .5)), (.3, mix(GOLD, WHITE, .3)), (.6, GOLD), (1, mix(GOLD, BLACK, .6))]
    out.append('<linearGradient id="gilt">' + "".join(f'<stop offset="{o}" stop-color="{k}"/>' for o, k in gilt) + "</linearGradient>")
    return "".join(out)


def spine(x, y, w, h, k, style=0):
    """One book standing on y. k picks the cloth, style the tooling."""
    top = y - h
    pale = theme.light(BOOKS[k]) > .5
    tool = mix(BOOKS[k], BLACK, .6) if pale else "url(#gilt)"
    bow = min(w * .05, 2)
    out = [path(f"M{x:.1f} {y}V{top+bow:.1f}Q{x+w/2:.1f} {top-bow:.1f} {x+w:.1f} {top+bow:.1f}V{y}Z", f"url(#c{k})")]
    bands = [h * .06, h * .06 + 4, h - h * .06 - 4, h - h * .06] if style % 3 else [h * .08, h - h * .08]
    out += [rect(f"{x:.1f}", f"{top+b:.1f}", f"{w:.1f}", 1, tool, 0, 'opacity=".8"') for b in bands]
    if style % 4 == 1:      # raised cords
        for b in (h * .15, h * .85):
            out.append(rect(f"{x:.1f}", f"{top+b-2:.1f}", f"{w:.1f}", 1.5, WHITE, 0, 'opacity=".13"') + rect(f"{x:.1f}", f"{top+b:.1f}", f"{w:.1f}", 2.5, BLACK, 0, 'opacity=".32"'))
    return "".join(out)


def ink(k):
    return mix(BOOKS[k], BLACK, .78) if theme.light(BOOKS[k]) > .5 else mix(GOLD, WHITE, .28)


# ---------------------------------------------------------------- banner
def hero(recent, show_messages=False):
    """recent: newest first, [{repo, date, message}] from GitHub."""
    n = max(len(recent), 1)
    step = 100 / n
    cycle = "animation:now %.1fs infinite" % (n * 4.5) if n > 1 else "opacity:1"
    css = f"""
.now{{opacity:0;{cycle}}}.now.first{{opacity:1}}
@keyframes now{{0%{{opacity:0}}3%,{step-3:.1f}%{{opacity:1}}{step:.1f}%,100%{{opacity:0}}}}
.sweep{{animation:sweep 14s ease-in-out infinite}}@keyframes sweep{{0%,10%{{transform:translateX(-260px)}}70%,100%{{transform:translateX(520px)}}}}
.out{{animation:out 25s ease-in-out infinite}}@keyframes out{{0%,2%,18%,100%{{transform:none}}6%,14%{{transform:translateY(-10px)}}}}
.rule{{transform-origin:46px 0;animation:rule 1.8s ease-out 1}}@keyframes rule{{from{{transform:scaleX(0)}}}}
"""
    s = Svg(900, 400, "Soumya Vinod. I build AI that has to show its evidence.",
            "A row of bound volumes in low light, titled CaseIQ, Tempest, Armavour, HeatPath and APAAR Integrity.", css)
    s.add(f"<defs>{cloth()}</defs>", rect(0, 0, 900, 400, BACK),
          f'<radialGradient id="room" cx=".78" cy=".35" r=".6"><stop stop-color="{mix(PANEL, LINE, .45)}"/><stop offset="1" stop-color="{BACK}"/></radialGradient>',
          rect(0, 0, 900, 400, "url(#room)"))
    base = 344
    # (title or None, width, height, cloth, tooling)
    row = [(None, 22, 226, 5, 2), (None, 30, 250, 2, 1), ("CaseIQ", 50, 282, 0, 1), (None, 20, 238, 6, 0), ("Tempest", 46, 262, 3, 2), ("Armavour", 48, 290, 4, 1),
           (None, 26, 244, 1, 2), ("HeatPath", 44, 256, 2, 2), ("APAAR Integrity", 50, 276, 7, 1), (None, 24, 232, 0, 0), (None, 32, 254, 5, 1), (None, 26, 240, 3, 2)]
    x, k = 500, 0
    s.add(f'<linearGradient id="ends"><stop stop-color="{BLACK}"/><stop offset=".17" stop-color="{WHITE}"/><stop offset=".86" stop-color="{WHITE}"/><stop offset="1" stop-color="{BLACK}"/></linearGradient>',
          f'<mask id="fade" maskUnits="userSpaceOnUse" x="498" y="0" width="402" height="400">{rect(498, 0, 402, 400, "url(#ends)")}</mask><g mask="url(#fade)">')
    for title, w, h, c, style in row:
        art = spine(x, base, w, h, c, style)
        if title:
            art += f'<g transform="translate({x + w/2 + 7.5:.1f} {base - h/2 + s.width(title, "display", 22)/2:.1f}) rotate(-90)">' + s.text(0, 0, title, "display", 22, ink(c)) + "</g>"
            art = f'<g class="out" style="animation-delay:{k*5}s">{art}</g>'
            k += 1
        s.add(art)
        x += w + 1
    # light moving slowly over the spines
    s.add(f'<linearGradient id="beam"><stop stop-color="{TEXT}" stop-opacity="0"/><stop offset=".5" stop-color="{TEXT}" stop-opacity=".15"/><stop offset="1" stop-color="{TEXT}" stop-opacity="0"/></linearGradient>',
          f'<clipPath id="stage"><rect x="498" y="0" width="402" height="{base}"/></clipPath><g clip-path="url(#stage)"><g class="sweep">',
          rect(560, 0, 190, 400, "url(#beam)", 0, 'transform="skewX(-10)"'), "</g></g></g>")
    s.add(f'<linearGradient id="ledge" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{mix(WOOD, GOLD, .16)}"/><stop offset=".12" stop-color="{WOOD}"/><stop offset="1" stop-color="{BACK}"/></linearGradient>',
          rect(0, base, 900, 56, "url(#ledge)"), rect(0, base, 900, 1, mix(WOOD, GOLD, .45)))
    s.add(s.text(44, 132, "Soumya Vinod", "display", 60, TEXT), f'<g class="rule">{rect(46, 156, 56, 1.5, GOLD)}</g>',
          s.text(46, 196, "I build AI that has to show its evidence.", "display", 22, GOLD),
          s.text(46, 226, "Full-stack and AI/ML developer, final-year MCA, Mumbai", "text", 15.5, QUIET))
    if recent:
        s.add(s.text(46, 284, "Latest work", "text", 14, QUIET))
    for i, c in enumerate(recent):
        words = c["message"] if show_messages and c["message"] else "latest commit"
        tail = f", {day(c['date'])}"
        words = fit(s, f"{c['repo']}: {words}", "text", 16, 410 - s.width(tail, "text", 16)) + tail
        s.add(s.text(46, 308, words, "text", 16, TEXT,
                     extra=f'class="now{" first" if i == 0 else ""}" style="animation-delay:{i*4.5}s"'))
    return s


# ---------------------------------------------------------------- shelf
LEVELS = [("Languages", "Backend", "Databases"), ("Frontend", "AI and data"), ("Testing", "Hosting")]


def shelf(groups, keep=()):
    """groups: [(label, [(tool, repos using it), ...]), ...]. More repos, taller book. keep: tools never dropped."""
    css = """
.pull{animation:pull 48s ease-in-out infinite}@keyframes pull{0%,1%,7%,100%{transform:none}3%,5%{transform:translateY(-7px)}}
.sweep{animation:sweep 18s ease-in-out infinite}@keyframes sweep{0%,8%{transform:translateX(-300px)}72%,100%{transform:translateX(960px)}}
"""
    s = Svg(900, 672, "", "One book for each tool. Taller books are used in more repos.", css)
    s.add(f"<defs>{cloth()}</defs>", rect(0, 0, 900, 672, WOOD),
          f'<linearGradient id="bay" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{BLACK}"/><stop offset=".35" stop-color="{DEEP}"/><stop offset="1" stop-color="{mix(BACK, PANEL, .8)}"/></linearGradient>',
          f'<linearGradient id="beam"><stop stop-color="{TEXT}" stop-opacity="0"/><stop offset=".5" stop-color="{TEXT}" stop-opacity=".09"/><stop offset="1" stop-color="{TEXT}" stop-opacity="0"/></linearGradient>',
          f'<linearGradient id="drop" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{BLACK}" stop-opacity=".6"/><stop offset="1" stop-color="{BLACK}" stop-opacity="0"/></linearGradient>')
    floors = (204, 424, 644)
    for y in floors:
        s.add(rect(14, y - 190, 872, 190, "url(#bay)"))
    top = max([n for _, g in groups for _, n in g], default=1)
    shown, i, rng = [], 0, random.Random(7)
    for names, y in zip(LEVELS, floors):
        level = [(label, list(g)) for label, g in groups if label in names]
        while sum(len(g) for _, g in level) > 23:                 # full: drop the least used tool
            spare = [(n, g, b) for _, g in level for b, n in g if b not in keep]
            if not spare:
                break
            n, g, b = min(spare, key=lambda r: (r[0], -len(r[1])))
            g.remove((b, n))
        gap, right = 26, 882
        count = max(sum(len(g) for _, g in level), 1)
        w = max(min((right - 24 - gap * max(len(level) - 1, 0)) / count, 37), 26)
        x = 22
        for label, g in level:
            start = x
            for b, uses in g:
                h = min(max(s.width(b, "display", 16.5) + 46, 84 + 88 * uses / top), 172)
                k = (i * 3 + i // 8) % 8
                s.add(f'<g class="pull" style="animation-delay:{i*11 % 48}s">', spine(x, y, w - 1, h, k, i),
                      f'<g transform="translate({x + w/2 + 5:.1f} {y - h/2 + s.width(b, "display", 16.5)/2:.1f}) rotate(-90)">', s.text(0, 0, b, "display", 16.5, ink(k)), "</g></g>")
                shown.append(b)
                x += w
                i += 1
            s.add(s.text(start + 2, y + 20, label, "text", 13.5, QUIET))
            x += gap
        # plain volumes in the dark fill the rest of the row
        s.add('<g opacity=".3">')
        while x < right - 14:
            fw = min(rng.choice([17, 21, 25, 29]), right - x)
            s.add(spine(x, y, fw - 1, rng.randrange(108, 158), rng.choice([0, 1, 2, 5, 6, 7]), rng.randrange(4)))
            x += fw
        s.add("</g>", rect(14, y - 190, 872, 60, "url(#drop)"), rect(14, y, 872, 1, mix(WOOD, GOLD, .4)))
    s.add('<clipPath id="bays">' + "".join(f'<rect x="14" y="{y-190}" width="872" height="190"/>' for y in floors) + '</clipPath><g clip-path="url(#bays)"><g class="sweep">',
          rect(100, 0, 240, 672, "url(#beam)", 0, 'transform="skewX(-10)"'), "</g></g>")
    s.title = "My shelf: " + ", ".join(shown)
    return s


def button(label, main=False):
    s = Svg(10, 44, label)
    s.w = round(s.width(label, "bold", 15.5) + 44)
    s.add(rect(0, 0, s.w, 44, GOLD if main else PANEL), "" if main else f'<rect x=".75" y=".75" width="{s.w-1.5}" height="42.5" rx="5.5" fill="none" stroke="{LINE}" stroke-width="1.5"/>',
          s.text(22, 27.5, label, "bold", 15.5, BACK if main else TEXT))
    return s
