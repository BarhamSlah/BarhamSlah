#!/usr/bin/env python3
"""Generate assets/achievements.svg from real GitHub data (REST API via `gh`).

No third-party image service involved, so the card can't disappear when a
public host goes down. Every number comes from the GitHub API; nothing is
invented. Unearned tiers are shown dimmed.
"""
import json
import subprocess
import sys
from datetime import datetime, timezone

USER = sys.argv[1] if len(sys.argv) > 1 else "BarhamSlah"
OUT = sys.argv[2] if len(sys.argv) > 2 else "assets/achievements.svg"

TIERS = ["Bronze", "Silver", "Gold"]
TIER_COLORS = {"None": "#30363D", "Bronze": "#CD7F32", "Silver": "#C0C7D0", "Gold": "#E6B566"}


def gh(path, jq=None):
    cmd = ["gh", "api", "-H", "Accept: application/vnd.github+json", path]
    if jq:
        cmd += ["--jq", jq]
    out = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    return out.strip() if jq else json.loads(out)


user = gh(f"users/{USER}")
repos = gh(f"users/{USER}/repos?per_page=100&type=owner")
commits = int(gh(f"search/commits?q=author:{USER}&per_page=1", ".total_count"))

stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
langs = {r["language"] for r in repos if r.get("language") and not r.get("fork")}
created = datetime.fromisoformat(user["created_at"].replace("Z", "+00:00"))
years = (datetime.now(timezone.utc) - created).days // 365

# (label, value, [bronze, silver, gold] thresholds)
metrics = [
    ("Commits", commits, [50, 250, 1000]),
    ("Repositories", user["public_repos"], [3, 10, 25]),
    ("Languages", len(langs), [2, 4, 6]),
    ("Followers", user["followers"], [5, 25, 100]),
    ("Stars", stars, [1, 10, 50]),
    ("Years on GitHub", years, [1, 3, 5]),
]


def tier(value, thresholds):
    earned = "None"
    for name, t in zip(TIERS, thresholds):
        if value >= t:
            earned = name
    return earned


W, H, COLS = 840, 210, 6
cell = W / COLS
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub achievements">',
    f'<rect width="{W}" height="{H}" rx="10" fill="#0D1117"/>',
]
for i, (label, value, th) in enumerate(metrics):
    t = tier(value, th)
    color = TIER_COLORS[t]
    cx = cell * i + cell / 2
    opacity = "0.45" if t == "None" else "1"
    parts += [
        f'<g opacity="{opacity}">',
        f'<circle cx="{cx:.0f}" cy="78" r="38" fill="none" stroke="{color}" stroke-width="4"/>',
        f'<text x="{cx:.0f}" y="88" text-anchor="middle" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="28" font-weight="700" fill="{color if t != "None" else "#8B949E"}">{value}</text>',
        f'<text x="{cx:.0f}" y="146" text-anchor="middle" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="14" font-weight="600" fill="#C9D1D9">{label}</text>',
        f'<text x="{cx:.0f}" y="168" text-anchor="middle" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="12" fill="#8B949E">{t if t != "None" else "Locked"}</text>',
        "</g>",
    ]
parts.append("</svg>")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(parts) + "\n")
print(f"wrote {OUT}: commits={commits} repos={user['public_repos']} langs={len(langs)} "
      f"followers={user['followers']} stars={stars} years={years}")
