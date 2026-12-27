"""Made-up data in the same shape GitHub returns, for previews only."""
import datetime as dt
import random

from contributions import LEVELS

STACKS = [{"fastapi", "pydantic", "pgvector", "asyncpg", "groq", "alembic", "httpx", "uvicorn", "onnxruntime", "ruff", "react-router-dom", "react", "vite", "tailwindcss", "pytest"},
          {"fastapi", "pydantic", "google-genai", "groq", "geopandas", "shapely", "networkx", "osmnx", "uvicorn", "deck.gl", "d3-contour", "eslint", "react", "vite", "tailwindcss", "maplibre-gl", "pytest"},
          {"playwright", "sqlalchemy", "react", "vite", "pytest"},
          {"fastapi", "pydantic", "supabase", "scikit-learn", "react", "vite", "tailwindcss", "pytest"},
          {"fastapi", "expo", "react", "react-native", "leaflet", "httpx"}, {"fastapi", "sqlalchemy", "mediapipe", "opencv-python", "react", "vite"}]


def calendar():
    rng = random.Random(8)
    end = dt.date.today()
    day = end - dt.timedelta(days=364)
    day -= dt.timedelta(days=(day.weekday() + 1) % 7)
    weeks, total = [], 0
    while day <= end:
        days = []
        for wd in range(7):
            if day > end:
                break
            lvl = rng.choices(range(5), [5, 4, 3, 2, 1])[0]
            total += lvl * 3
            days.append({"date": day.isoformat(), "weekday": wd, "contributionCount": lvl * 3,
                         "contributionLevel": LEVELS[lvl]})
            day += dt.timedelta(days=1)
        weeks.append({"contributionDays": days})
    return {"totalContributions": total, "weeks": weeks}


def data(featured):
    now = dt.datetime.now(dt.timezone.utc)
    repos, packages = {}, {}
    for i, full in enumerate(featured):
        when = (now - dt.timedelta(days=i * 5 + 1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        langs = [("Python", 70), ("TypeScript", 25), ("CSS", 5)] if i != 4 else [("TypeScript", 80), ("Python", 20)]
        entry = lambda p, kids=(): {"name": p, "path": p, "type": "tree" if kids else "blob",
                                    "object": {"entries": [{"name": k, "path": f"{p}/{k}", "type": "blob"} for k in kids]}}
        repos[full.lower()] = {
            "nameWithOwner": full, "name": full.split("/")[1], "stargazerCount": i % 3,
            "primaryLanguage": {"name": langs[0][0]},
            "languages": {"edges": [{"size": n, "node": {"name": l}} for l, n in langs]},
            "defaultBranchRef": {"target": {"committedDate": when, "all": {"totalCount": 100 + i * 11},
                                            "mine": {"nodes": [{"messageHeadline": "feat: sample commit", "committedDate": when}]}}},
            "tree": {"entries": [entry("Dockerfile"), entry("render.yaml"), entry("web", ["vercel.json"]),
                                 entry(".github", ["workflows"])]}}
        packages[full.lower()] = STACKS[i % len(STACKS)]
    return {"calendar": calendar(), "repos": repos, "packages": packages, "merged": 42,
            "by_repo": [(f.split("/")[1], 240 - i * 41) for i, f in enumerate(featured)]}
