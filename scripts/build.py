"""Draws every picture on the profile from live GitHub data.

    GITHUB_TOKEN=... python scripts/build.py   # real data, as the workflow does
    python scripts/build.py --sample           # made-up data, to preview changes

Nothing is written unless every picture could be drawn, so a failed run
leaves the last good pictures on the profile.
"""
import argparse
import os
from pathlib import Path

import art
import contributions
import github_data as gh
import panels
import tryit

# Set to True to show commit messages in the banner, not just repo and date.
SHOW_COMMIT_MESSAGES = False

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "Soumya-Vinod"))
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "dist")
    a = ap.parse_args()
    featured = [p["repo"] for p in panels.PROJECTS.values()]
    if a.sample:
        import sample
        data = sample.data(featured)
    elif os.environ.get("GITHUB_TOKEN"):
        data = gh.collect(os.environ["GITHUB_TOKEN"], a.user, featured)
    else:
        raise SystemExit("Set GITHUB_TOKEN, or use --sample to preview.")

    pictures = {"hero": art.hero(gh.recent_commits(data), SHOW_COMMIT_MESSAGES),
                "shelf": art.shelf(gh.books(data), {b for g in gh.ALSO.values() for b in g}),
                "contributions": contributions.grid(data["calendar"], data["merged"], data["by_repo"]),
                "link-linkedin": art.button("LinkedIn", True),
                "link-caseiq": art.button("Try CaseIQ"),
                "link-apaar": art.button("Try APAAR Integrity")}
    pictures.update(panels.pictures({key: gh.card_facts(data, p["repo"]) for key, p in panels.PROJECTS.items()}))
    pictures["link-code"] = art.button("See the code")
    for name, draw in tryit.PICTURES.items():
        pictures[name] = draw()
    for name, svg in pictures.items():
        svg.save(a.out / f"{name}.svg")
    print(f"drew {len(pictures)} pictures from {len(data['repos'])} repos")
