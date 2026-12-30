"""The contribution grid: one square for each day of the last year, brighter means busier."""
import datetime as dt

import theme
from svgkit import Svg, circle, path, rect
from theme import ALERT, BACK, GOLD, LINE, PANEL, QUIET, TEXT, mix

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
SHADES = theme.STEPS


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


def grid(cal, merged, by_repo=()):
    weeks = cal["weeks"][-53:]
    days = [d for w in weeks for d in w["contributionDays"]]
    count = [d["contributionCount"] for d in days]
    now, best = current_streak(days), longest_streak(days)
    by_day = [sum(d["contributionCount"] for d in days if d["weekday"] == k) for k in range(7)]
    busiest = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"][by_day.index(max(by_day))] if any(by_day) else "None yet"
    plural = lambda n: f"{n:,} day{'' if n == 1 else 's'}"
    s = Svg(900, 456, f"{cal['totalContributions']:,} contributions in the last year. {sum(count[-7:])} in the last 7 days. "
            f"Streak {plural(now)}, best {plural(best)}. {merged} pull requests merged. Busiest day: {busiest}.",
            "One square for each day. Brighter squares had more contributions.")
    s.add(rect(0, 0, 900, 456, BACK), s.text(34, 46, f"{cal['totalContributions']:,} contributions in the last year", "display", 24, TEXT))
    for i, (big, small) in enumerate([(f"{sum(count[-7:]):,}", "in the last 7 days"), (plural(now), f"streak now, best is {best:,}"),
                                      (f"{merged:,}", "pull requests merged"), (busiest, "busiest day")]):
        x = 34 + i * 212
        s.add(rect(x, 64, 200, 58, PANEL, 10), s.text(x + 14, 90, big, "bold", 20, GOLD), s.text(x + 14, 110, small, "text", 13.5, TEXT))
    pitch, left, top = 15.6, 66, 244
    # weekly total as a soft line over the grid
    totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    high = max(totals + [1])
    pts = [(left + k * pitch + 6.5, 212 - 58 * v / high) for k, v in enumerate(totals)]
    curve = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(
        f"C{(a[0]+b[0])/2:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}" for a, b in zip(pts, pts[1:]))
    s.add(f'<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{QUIET}" stop-opacity=".45"/>'
          f'<stop offset="1" stop-color="{QUIET}" stop-opacity="0"/></linearGradient>',
          path(f"{curve}L{pts[-1][0]:.1f} 214L{pts[0][0]:.1f} 214Z", "url(#fade)"),
          path(curve, extra=f'stroke="{QUIET}" stroke-width="2.5" stroke-linecap="round"'))
    if any(totals):
        px, py = pts[totals.index(high)]
        words = f"Busiest week: {high:,}"
        w = s.width(words, "bold", 12.5) + 20
        bx = min(max(px + 12, 40), 880 - w)
        if px + 12 + w > 880:
            bx = px - 12 - w
        s.add(circle(f"{px:.1f}", f"{py:.1f}", 5, GOLD, f'stroke="{BACK}" stroke-width="2.5"'),
              rect(f"{bx:.1f}", f"{py-11:.1f}", f"{w:.1f}", 22, GOLD, 11), s.text(bx + 10, py + 4.5, words, "bold", 12.5, BACK))
    for k, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        s.add(s.text(58, top + k * pitch + 10.5, lab, "bold", 12, QUIET, "end"))
    last_label, month = -9, None
    for i, w in enumerate(weeks):
        x = left + i * pitch
        m = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if m.month != month:
            ahead = weeks[min(i + 2, len(weeks) - 1)]["contributionDays"][0]["date"]
            # skip a month with under three columns left, so the next one gets its label
            if i - last_label > 2 and i < len(weeks) - 1 and dt.date.fromisoformat(ahead).month == m.month:
                s.add(s.text(x, top - 9, f"{m:%b}", "bold", 12.5, QUIET))
                last_label = i
            month = m.month
        for d in w["contributionDays"]:
            s.add(rect(f"{x:.1f}", f"{top + d['weekday'] * pitch:.1f}", 13, 13, SHADES[LEVELS.index(d["contributionLevel"])], 3))
    x, y = left + (len(weeks) - 1) * pitch, top + days[-1]["weekday"] * pitch
    s.add(f'<rect x="{x-1.5:.1f}" y="{y-1.5:.1f}" width="16" height="16" rx="4" fill="none" stroke="{GOLD}" stroke-width="2.5"/>')
    x = 758
    s.add(s.text(x - 8, 374, "Less", "bold", 12.5, QUIET, "end"))
    for i, c in enumerate(SHADES):
        s.add(rect(x + i * 17, 363, 13, 13, c, 3))
    s.add(s.text(x + 92, 374, "More", "bold", 12.5, QUIET))
    # where my commits went
    if by_repo:
        rows = list(by_repo[:5])
        rest = sum(n for _, n in by_repo[5:])
        if rest:
            rows.append(("Others", rest))
        whole = sum(n for _, n in rows)
        colours = [GOLD, "#cfe3cf", "#7ba488", "#48735a", mix(ALERT, PANEL, .2), LINE]
        s.add('<clipPath id="split"><rect x="34" y="394" width="832" height="16" rx="8"/></clipPath><g clip-path="url(#split)">')
        x = 34
        for (_, n), c in zip(rows, colours):
            w = 832 * n / whole
            s.add(rect(f"{x:.1f}", 394, f"{max(w - 2, 1):.1f}", 16, c))
            x += w
        s.add("</g>")
        x = 34
        for (name, n), c in zip(rows, colours):
            words = f"{name if len(name) < 17 else name[:14] + '...'} {100 * n / whole:.0f}%"
            s.add(circle(x + 5, 431, 5, c), s.text(x + 16, 435.5, words, "bold", 13, TEXT))
            x += s.width(words, "bold", 13) + 34
        s.add(s.text(34, 374, "Where my commits went", "bold", 14.5, TEXT))
    return s
