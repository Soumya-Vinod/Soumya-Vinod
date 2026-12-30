"""Everything the pictures show is read from GitHub here. Public repos only."""
import json
import re
import sys
import urllib.request

import tomllib

USER = """query($login:String!){user(login:$login){id}}"""

REPO = """fragment R on Repository{
  nameWithOwner name stargazerCount primaryLanguage{name}
  languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}
  defaultBranchRef{target{... on Commit{
    committedDate
    all:history{totalCount}
    mine:history(first:5,author:{id:$id}){nodes{messageHeadline committedDate}}
  }}}
  tree:object(expression:"HEAD:"){... on Tree{entries{
    name path type object{... on Tree{entries{name path type}}}
  }}}
}"""

PROFILE = """query($login:String!,$id:ID!){
  user(login:$login){
    contributionsCollection{
      commitContributionsByRepository(maxRepositories:25){repository{name isPrivate} contributions{totalCount}}
      contributionCalendar{
      totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}
    }}
    pullRequests(states:MERGED){totalCount}
    repositories(first:50,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,
                 orderBy:{field:PUSHED_AT,direction:DESC}){nodes{...R}}
  }
}""" + REPO


def ask(token, query, variables, missing_ok=False):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=60) as r:
        reply = json.load(r)
    errors = reply.get("errors") or []
    if missing_ok:  # a renamed or deleted repo must not stop the rest
        for e in errors:
            if e.get("type") == "NOT_FOUND":
                print("warning:", e.get("message"), file=sys.stderr)
        errors = [e for e in errors if e.get("type") != "NOT_FOUND"]
    if errors or not reply.get("data"):
        raise SystemExit(f"GitHub query failed: {errors or reply}")
    return reply["data"]


def featured_query(names):
    parts = []
    for i, full in enumerate(names):
        owner, name = full.split("/")
        parts.append(f"r{i}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{...R}}")
    return "query($id:ID!){" + " ".join(parts) + "}" + REPO


MANIFEST = re.compile(r"^(requirements[^/]*\.txt|pyproject\.toml|package\.json)$")


def files_of(repo):
    """Paths in the top two folder levels."""
    for e in (repo.get("tree") or {}).get("entries") or []:
        yield e["path"]
        for sub in (e.get("object") or {}).get("entries") or []:
            yield sub["path"]


def manifests_query(repos):
    parts, where = [], {}
    for i, r in enumerate(repos):
        paths = [p for p in files_of(r) if MANIFEST.match(p.rsplit("/", 1)[-1])]
        if not paths:
            continue
        owner, name = r["nameWithOwner"].split("/")
        inner = []
        for j, p in enumerate(paths):
            where[f"r{i}", f"f{j}"] = (r["nameWithOwner"], p)
            inner.append(f"f{j}:object(expression:{json.dumps('HEAD:' + p)}){{... on Blob{{text}}}}")
        parts.append(f"r{i}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)}){{{' '.join(inner)}}}")
    return ("query{" + " ".join(parts) + "}") if parts else None, where


def packages(path, text):
    """Package names listed in one requirements.txt, pyproject.toml or package.json."""
    name = lambda s: re.split(r"[\s\[<>=!~;@,(]", s.strip(), maxsplit=1)[0].lower().replace("_", "-")
    try:
        if path.endswith(".json"):
            d = json.loads(text)
            return {k.lower() for part in ("dependencies", "devDependencies") for k in d.get(part) or {}}
        if path.endswith(".toml"):
            d = tomllib.loads(text)
            p = d.get("project") or {}
            rows = list(p.get("dependencies") or [])
            for group in (p.get("optional-dependencies") or {}).values():
                rows += group
            rows += [r for g in (d.get("dependency-groups") or {}).values() for r in g if isinstance(r, str)]
            poetry = (d.get("tool") or {}).get("poetry") or {}
            return {name(r) for r in rows} | {k.lower() for k in poetry.get("dependencies") or {}}
        rows = [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith(("#", "-"))]
        return {name(r) for r in rows}
    except (ValueError, AttributeError, TypeError) as e:
        print(f"warning: could not read {path}: {e}", file=sys.stderr)
        return set()


def commits_by_repo(c):
    """[(repo, my commits in the last year)], public repos only, most first."""
    rows = [(r["repository"]["name"], r["contributions"]["totalCount"])
            for r in c["commitContributionsByRepository"] if not r["repository"]["isPrivate"]]
    return sorted((r for r in rows if r[1]), key=lambda r: -r[1])


def collect(token, login, featured):
    uid = ask(token, USER, {"login": login})["user"]["id"]
    user = ask(token, PROFILE, {"login": login, "id": uid})["user"]
    cards = ask(token, featured_query(featured), {"id": uid}, missing_ok=True)
    cards = [r for r in cards.values() if r]
    profile_repo = f"{login}/{login}".lower()
    repos = {r["nameWithOwner"].lower(): r for r in user["repositories"]["nodes"] + cards
             if r["nameWithOwner"].lower() != profile_repo}
    used = {k: set() for k in repos}
    query, where = manifests_query(list(repos.values()))
    if query:
        reply = ask(token, query, {}, missing_ok=True)
        for (r, f), (full, p) in where.items():
            blob = (reply.get(r) or {}).get(f) or {}
            if blob.get("text"):
                used[full.lower()] |= packages(p, blob["text"])
    return {"calendar": user["contributionsCollection"]["contributionCalendar"],
            "repos": repos, "packages": used, "merged": user["pullRequests"]["totalCount"],
            "by_repo": commits_by_repo(user["contributionsCollection"])}


# ------------------------------------------------- shaping it for the pictures
def head(repo):
    return ((repo.get("defaultBranchRef") or {}).get("target")) or None


def recent_commits(data, count=4):
    """My newest commit in each of the repos I touched last."""
    out = []
    for r in data["repos"].values():
        commits = ((head(r) or {}).get("mine") or {}).get("nodes") or []
        commits = [c for c in commits if not c["messageHeadline"].startswith("Merge ")] or commits
        if commits:
            out.append({"repo": r["name"], "date": commits[0]["committedDate"],
                        "message": commits[0]["messageHeadline"]})
    return sorted(out, key=lambda c: c["date"], reverse=True)[:count]


def card_facts(data, full):
    r = data["repos"].get(full.lower())
    if not r or not head(r):
        return None
    return {"commits": head(r)["all"]["totalCount"], "latest": head(r)["committedDate"],
            "stars": r["stargazerCount"], "language": (r["primaryLanguage"] or {}).get("name")}


MARKUP = {"HTML", "CSS", "SCSS", "Shell", "PowerShell", "Batchfile", "Dockerfile", "Mako", "Makefile",
          "TeX", "Procfile", "PLpgSQL", "Jinja"}

# Always on the shelf, for tools that leave no trace in a repo (like Postman) or repos that aren't mine.
# The number is repos I used it in; if GitHub finds more, the higher number wins.
ALSO = {"Languages": {"Java": 1}, "Databases": {"PostgreSQL": 1, "MySQL": 1, "SQLite": 1},
        "Testing": {"Postman": 1, "Thunder Client": 1}}

# book: package names that count as using it. Add a line to teach the shelf a new package.
BOOKS = [
    ("Backend", {"FastAPI": ["fastapi"], "Django": ["django"], "Flask": ["flask"], "Express": ["express"],
     "Pydantic": ["pydantic", "pydantic-settings"], "SQLAlchemy": ["sqlalchemy"], "Alembic": ["alembic"], "Celery": ["celery"],
     "HTTPX": ["httpx"], "Uvicorn": ["uvicorn"], "Prisma": ["prisma", "@prisma/client"]}),
    ("Databases", {"PostgreSQL": ["asyncpg", "psycopg", "psycopg2", "psycopg2-binary", "pg"], "pgvector": ["pgvector"],
     "MySQL": ["pymysql", "aiomysql", "mysqlclient", "mysql-connector-python", "mysql2"],
     "SQLite": ["aiosqlite", "sqlite3", "better-sqlite3"], "Redis": ["redis"], "Milvus": ["pymilvus"],
     "MongoDB": ["pymongo", "motor", "mongoose"], "Supabase": ["supabase", "@supabase/supabase-js"]}),
    ("Frontend", {"React": ["react"], "Next.js": ["next"], "Vue": ["vue"], "Svelte": ["svelte"], "Vite": ["vite"],
     "Tailwind": ["tailwindcss"], "Expo": ["expo"], "React Native": ["react-native"], "MapLibre": ["maplibre-gl"],
     "deck.gl": ["deck.gl", "@deck.gl/core"], "Leaflet": ["leaflet"], "D3": ["d3", "d3-contour", "d3-scale"], "Recharts": ["recharts"],
     "React Router": ["react-router", "react-router-dom"], "React Query": ["@tanstack/react-query"], "Zustand": ["zustand"],
     "Motion": ["motion", "framer-motion"], "Three.js": ["three"]}),
    ("AI and data", {"Gemini": ["google-genai", "google-generativeai"], "Groq": ["groq"], "OpenAI": ["openai"], "LiteLLM": ["litellm"],
     "LangChain": ["langchain"], "LangGraph": ["langgraph"], "scikit-learn": ["scikit-learn"], "ONNX": ["onnxruntime"],
     "PyTorch": ["torch"], "TensorFlow": ["tensorflow"], "Transformers": ["transformers", "sentence-transformers"],
     "spaCy": ["spacy"], "OpenCV": ["opencv-python", "opencv-python-headless"], "MediaPipe": ["mediapipe"], "YOLO": ["ultralytics"],
     "pandas": ["pandas"], "NumPy": ["numpy"], "SciPy": ["scipy"], "Matplotlib": ["matplotlib"], "GeoPandas": ["geopandas"],
     "Shapely": ["shapely"], "NetworkX": ["networkx"], "OSMnx": ["osmnx"], "Earth Engine": ["earthengine-api"]}),
    ("Testing", {"Playwright": ["playwright", "@playwright/test"], "pytest": ["pytest"], "Vitest": ["vitest"], "Jest": ["jest"],
     "Ruff": ["ruff"], "ESLint": ["eslint"], "mypy": ["mypy"]}),
]


def books(data):
    """Tools grouped for the shelf, each with the number of repos using it."""
    langs, tools = {}, [dict() for _ in BOOKS]
    hosting = {}
    for key, r in data["repos"].items():
        edges = r["languages"]["edges"]
        total = sum(e["size"] for e in edges) or 1
        for e in edges:
            n = e["node"]["name"]
            if n not in MARKUP and e["size"] / total >= .05:
                langs[n] = langs.get(n, 0) + 1
        have = data["packages"].get(key, set())
        for group, found in zip([b for _, b in BOOKS], tools):
            for book, names in group.items():
                if have.intersection(names):
                    found[book] = found.get(book, 0) + 1
        paths = list(files_of(r))
        last = {p.rsplit("/", 1)[-1].lower() for p in paths}
        for book, yes in {"Docker": any(n.startswith(("dockerfile", "docker-compose", "compose.y")) for n in last),
                          "GitHub Actions": ".github/workflows" in paths, "Render": "render.yaml" in last,
                          "Vercel": "vercel.json" in last}.items():
            if yes:
                hosting[book] = hosting.get(book, 0) + 1
    named = [("Languages", langs), *zip([label for label, _ in BOOKS], tools), ("Hosting", hosting)]
    for label, g in named:
        for book, n in ALSO.get(label, {}).items():
            g[book] = max(g.get(book, 0), n)
    return [(label, sorted(g.items(), key=lambda b: (-b[1], b[0]))) for label, g in named if g]
