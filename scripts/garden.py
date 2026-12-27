"""The garden: one plant for each day of the last year, and a rabbit hopping past."""
from svgkit import (BLUSH, BUTTER, CREAM, FERN, FUR, FUR_DARK, MOSS, RUST, SAGE, Svg, circle,
                    panel, path, rect)

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
WALK = 36  # seconds for one trip across


def longest_streak(days):
    best = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    return best


def current_streak(days):
    """Days in a row up to now. Today still being empty does not break it."""
    if days and not days[-1]["contributionCount"]:
        days = days[:-1]
    run = 0
    for d in reversed(days):
        if not d["contributionCount"]:
            break
        run += 1
    return run


def plot(level, x, y, seed):
    """One day, on soil centred at x,y (cell is about 15 px)."""
    soil = f'<ellipse cx="{x:.1f}" cy="{y+4:.1f}" rx="5" ry="1.8" fill="#34422f"/>'
    if level == 0:
        return soil
    stem = {1: 5, 2: 7, 3: 8, 4: 9}[level]
    out = f'<path d="M{x:.1f} {y+4:.1f}v-{stem}" stroke="{FERN}" stroke-width="1.6"/>'
    leaf = lambda dx, dy, r, c: f'<ellipse cx="{x+dx:.1f}" cy="{y+dy:.1f}" rx="{r}" ry="{r*.62:.1f}" fill="{c}"/>'
    if level == 1:
        out += leaf(-1.9, -1, 2.4, "#6f8c5f") + leaf(1.9, -1.8, 2.4, "#6f8c5f")
    elif level == 2:
        out += leaf(-2.7, .4, 3, "#86a273") + leaf(2.7, -.8, 3, "#86a273") + leaf(0, -3.4, 2.6, SAGE)
    elif level == 3:
        out += "".join(leaf(a, b, 3.4, c) for a, b, c in
                       [(-3, 1, "#86a273"), (3, 1, "#86a273"), (-2, -2.6, SAGE), (2.2, -2.6, SAGE), (0, -5, "#c4d6ae")])
    else:
        petal = [BUTTER, CREAM, BLUSH][seed % 3]
        out += leaf(-2.8, 2, 3, "#86a273") + leaf(2.8, 2, 3, "#86a273")
        out += "".join(f'<circle cx="{x+a:.1f}" cy="{y-4+b:.1f}" r="2.3" fill="{petal}"/>'
                       for a, b in [(-2.4, 0), (2.4, 0), (0, -2.4), (0, 2.4)])
        out += f'<circle cx="{x:.1f}" cy="{y-4:.1f}" r="1.6" fill="{RUST}"/>'
    return soil + out


def walker():
    """Side view of the rabbit, feet at y=0, facing right."""
    return "".join([
        circle(-31, -20, 8, CREAM),
        f'<g class="flop">{path("M20 -44C8 -54 -6 -70 -4 -78C4 -82 24 -64 30 -48Z", FUR_DARK)}</g>',
        path("M12 -12H20V-3C24 -3 26 0 24 0H12Z", FUR_DARK),
        path("M-30 -16C-32 -36 -12 -42 4 -38C16 -36 26 -30 26 -20C26 -10 14 -6 -2 -6C-18 -6 -29 -6 -30 -16Z", FUR),
        path("M2 -7C12 -7 22 -10 25 -18C18 -20 6 -16 2 -7Z", CREAM),
        path("M17 -14H25V-3C29 -3 31 0 29 0H17Z", FUR),
        f'<g class="hind">{path("M-24 -20C-24 -30 -6 -30 -4 -18C-3 -11 -6 -6 -8 -4H2C7 -4 7 0 3 0H-20C-26 -4 -25 -12 -24 -20Z", FUR_DARK)}</g>',
        path("M14 -38C14 -50 26 -54 36 -51C46 -48 51 -41 50 -36C48 -28 38 -26 30 -26C20 -26 14 -30 14 -38Z", FUR),
        path("M50 -36C48 -28 38 -26 30 -26C32 -33 42 -38 50 -36Z", CREAM),
        f'<g class="flop">{path("M24 -48C18 -62 12 -80 18 -86C26 -86 36 -66 35 -50Z", FUR)}'
        f'{path("M26 -52C22 -62 18 -76 20 -80C25 -78 31 -64 31 -53Z", BLUSH)}</g>',
        circle(50, -38, 2.4, "#c9786a"), circle(38, -42, 2.2, MOSS),
        circle(38, -42, 5.8, "none", f'stroke="{MOSS}" stroke-width="1.6"')])


def garden(cal):
    weeks = cal["weeks"][-53:]
    days = [d for w in weeks for d in w["contributionDays"]]
    total, streak, now = cal["totalContributions"], longest_streak(days), current_streak(days)
    plural = lambda n: f"{n} day{'' if n == 1 else 's'}"
    pitch, left, top = 15.7, 38, 82
    css = f"""
.go{{animation:go {WALK}s linear infinite}}
@keyframes go{{from{{transform:translate(-70px,224px)}}to{{transform:translate(970px,224px)}}}}
.go{{transform:translate(450px,224px)}}
.hop{{animation:hop .9s infinite}}
@keyframes hop{{0%,18%,100%{{transform:translateY(0) rotate(0);animation-timing-function:cubic-bezier(.2,.7,.4,1)}}28%{{transform:translateY(-8px) rotate(-9deg)}}52%{{transform:translateY(-24px) rotate(0);animation-timing-function:cubic-bezier(.6,0,.8,.3)}}80%{{transform:translateY(-3px) rotate(8deg)}}}}
.hind{{transform-origin:-12px -14px;animation:hind .9s infinite}}
@keyframes hind{{0%,18%,88%,100%{{transform:none}}38%,60%{{transform:rotate(38deg) translateX(-5px)}}}}
.flop{{transform-origin:22px -44px;animation:flop .9s infinite}}
@keyframes flop{{0%,18%,100%{{transform:rotate(0)}}45%{{transform:rotate(-16deg)}}75%{{transform:rotate(9deg)}}}}
.row{{animation:stir {WALK}s ease-in-out infinite}}
@keyframes stir{{0%,3.4%,100%{{transform:none}}.8%{{transform:translateY(-5px)}}1.7%{{transform:translateY(1px)}}2.5%{{transform:translateY(-2px)}}}}
"""
    s = Svg(900, 240, f"{total:,} contributions in the last year, current streak {plural(now)}, longest {plural(streak)}",
            "Each day of the last year drawn as a plant. Busier days grow bigger plants, and the "
            "busiest ones flower. A rabbit hops past.", css)
    panel(s)
    s.add(s.text(38, 44, f"{total:,} contributions in the last year", "display", 23, CREAM),
          s.text(862, 43, f"Streak: {plural(now)} now, {plural(streak)} best", "bold", 16, BUTTER, "end"))
    for i, w in enumerate(weeks):
        x = left + i * pitch + pitch / 2
        delay = (x + 70) / 1040 * WALK
        s.add(f'<g class="row" style="animation-delay:{delay - WALK:.2f}s">')
        for d in w["contributionDays"]:
            s.add(plot(LEVELS.index(d["contributionLevel"]), x, top + d["weekday"] * pitch, i * 7 + d["weekday"]))
        s.add("</g>")
    s.add(rect(0, 222, 900, 18, "#3a3527"), rect(0, 222, 900, 4, "#6b5b3b"))
    s.add(f'<g class="go"><g transform="scale(.66)"><g class="hop">{walker()}</g></g></g>')
    return s
