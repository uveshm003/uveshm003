#!/usr/bin/env python3
"""Keeps the README's GitHub card live. .github/workflows/refresh.yml runs it every morning.

It redraws assets/github-light.svg and github-dark.svg, and rewrites the picture between
<!-- auto:github-card --> and <!-- /auto:github-card --> in README.md so the alt text matches.
If those markers are gone, the card was removed on purpose and there is nothing to do.

Run it by hand with:  python3 assets/refresh.py
It needs a GitHub token in $GITHUB_TOKEN or $GH_TOKEN, or a logged-in `gh`.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
README = HERE.parent / "README.md"
USER = "uveshm003"
CARD = re.compile(r"(<!-- auto:github-card -->)(.*?)(<!-- /auto:github-card -->)", re.S)
TOP = 4  # languages shown by name; the rest become "Other"

QUERY = """
query($user: String!, $after: String) {
  user(login: $user) {
    createdAt
    contributionsCollection { contributionCalendar { totalContributions } }
    repositories(first: 100, after: $after, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { languages(first: 50) { edges { size node { name } } } }
    }
  }
}
"""

# Series colours are checked for contrast and colour-blind separation. Keep their order.
THEMES = {
    "light": dict(tile="#f6f8fa", border="#d1d9e0", ink="#1f2328", muted="#59636e",
                  series=["#008A72", "#2D5BD0", "#B37A00", "#8E3B8A", "#8c959f"]),
    "dark": dict(tile="#151b23", border="#3d444d", ink="#f0f6fc", muted="#9198a1",
                 series=["#1FAE91", "#5B8DEF", "#C9902A", "#B76BB3", "#6e7681"]),
}
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def token():
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(name):
            return os.environ[name]
    return subprocess.run(["gh", "auth", "token"], check=True, capture_output=True, text=True).stdout.strip()


def fetch(auth):
    sizes, after = {}, None
    while True:
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": QUERY, "variables": {"user": USER, "after": after}}).encode(),
            headers={"Authorization": f"Bearer {auth}", "User-Agent": "profile-readme-refresh"},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.load(response)
        if data.get("errors"):
            sys.exit(f"GitHub said: {data['errors']}")
        user = data["data"]["user"]
        repos = user["repositories"]
        for repo in repos["nodes"]:
            for edge in repo["languages"]["edges"]:
                name = edge["node"]["name"]
                sizes[name] = sizes.get(name, 0) + edge["size"]
        if not repos["pageInfo"]["hasNextPage"]:
            break
        after = repos["pageInfo"]["endCursor"]
    total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    if not sizes or not total:
        sys.exit("GitHub returned no languages or contributions, so nothing was changed.")
    # Rounded down to the last hundred, so the card doesn't change every day.
    contributions = f"{total // 100 * 100:,}+" if total >= 100 else str(total)
    return contributions, str(repos["totalCount"]), user["createdAt"][:4], sizes


def split(sizes):
    total = sum(sizes.values())
    ranked = sorted(sizes.items(), key=lambda kv: (-kv[1], kv[0]))
    parts = [(name, size / total) for name, size in ranked[:TOP]]
    rest = sum(size for _, size in ranked[TOP:]) / total
    return parts + ([("Other", rest)] if rest else [])


def width(text, size):
    return len(text) * size * 0.54  # rough, for layout only


def text(x, y, size, fill, value, weight=400):
    return f'<text x="{x:.0f}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}">{value}</text>\n'


def card(theme, stats, parts, alt):
    out = [f'<rect x="1" y="1" width="718" height="150" rx="10" fill="{theme["tile"]}" stroke="{theme["border"]}"/>\n']
    x = 28
    for value, label in stats:
        out.append(text(x, 46, 26, theme["ink"], value, 600))
        x += width(value, 26) + 12
        out.append(text(x, 45, 16, theme["muted"], label))
        x += width(label, 16) + 24
    x, usable = 28.0, 664 - 2 * (len(parts) - 1)
    for colour, (_, share) in zip(theme["series"], parts):
        out.append(f'<rect x="{x:.1f}" y="72" width="{usable * share:.1f}" height="14" rx="3" fill="{colour}"/>\n')
        x += usable * share + 2
    x = 28
    for colour, (name, share) in zip(theme["series"], parts):
        label = f"{name} {share:.0%}"
        out.append(f'<rect x="{x:.0f}" y="110" width="12" height="12" rx="3" fill="{colour}"/>\n')
        out.append(text(x + 18, 121, 16, theme["ink"], label))
        x += 18 + width(label, 16) + 24
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="152" viewBox="0 0 720 152" '
        f'role="img" aria-label="{alt}" font-family="{FONT}">\n<title>{alt}</title>\n{"".join(out)}</svg>\n'
    )


def write(path, content):
    if path.exists() and path.read_text() == content:
        return False
    path.write_text(content)
    return True


def main():
    readme = README.read_text()
    if not CARD.search(readme):
        print("README.md has no GitHub card, so there is nothing to refresh.")
        return
    contributions, repos, joined, sizes = fetch(token())
    parts = split(sizes)
    alt = (
        f"{contributions} contributions in the last year, {repos} public repositories, on GitHub since {joined}. "
        "Languages in public repositories: " + ", ".join(f"{name} {share:.0%}" for name, share in parts) + "."
    )
    stats = [(contributions, "contributions in a year"), (repos, "public repos"), (joined, "joined GitHub")]
    changed = [write(HERE / f"github-{mode}.svg", card(theme, stats, parts, alt)) for mode, theme in THEMES.items()]
    picture = (
        '<picture>\n'
        '    <source media="(prefers-color-scheme: dark)" srcset="assets/github-dark.svg" />\n'
        f'    <img width="620" src="assets/github-light.svg" alt="{alt}" />\n'
        '  </picture>'
    )
    changed.append(write(README, CARD.sub(lambda m: m.group(1) + picture + m.group(3), readme, count=1)))
    print("Updated the GitHub card." if any(changed) else "Nothing changed.")


if __name__ == "__main__":
    main()
