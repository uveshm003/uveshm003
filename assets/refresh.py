#!/usr/bin/env python3
"""Keeps the README's numbers live. .github/workflows/refresh.yml runs it every morning.

It rewrites whatever sits between <!-- auto:NAME --> and <!-- /auto:NAME --> in README.md:
  numbers-chart, oss-chart   both charts (drawn by charts.py) and their alt text
  merged-list                every merged upstream PR, by project
  anchor-*                   Anchor's latest release and its module, test & decision-record counts
  date                       the last day any of the above changed

Run it by hand with:  python3 assets/refresh.py
It needs a GitHub token in $GITHUB_TOKEN or $GH_TOKEN, or a logged-in `gh`.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import charts

README = Path(__file__).resolve().parent.parent / "README.md"
USER = "uveshm003"
ANCHOR = f"{USER}/anchor-android"
# "Upstream" means other people's projects, so my own account and orgs don't count.
MERGED = f"author:{USER} is:pr is:merged -user:{USER} -org:lumaviz"

# Anything not listed here is counted as "Other", which always comes last.
LANGUAGES = {"Dart": "Dart & Flutter", "Kotlin": "Kotlin & Android", "Java": "Kotlin & Android", "Swift": "Swift"}

# PR titles lose their "fix(scope):" or "[package]" prefix on their own.
# Add a title here only when the cleaned one still reads badly.
TITLES = {
    "https://github.com/dart-lang/tools/pull/2735": "Print `||` in `UnionSelector.toString()`",
}

SEARCH = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest { number title url repository { nameWithOwner url primaryLanguage { name } } } }
  }
}
"""


def token():
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(name):
            return os.environ[name]
    return subprocess.run(["gh", "auth", "token"], check=True, capture_output=True, text=True).stdout.strip()


def api(path, body=None):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        data=json.dumps(body).encode() if body else None,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "profile-readme-refresh",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if isinstance(data, dict) and data.get("errors"):
        sys.exit(f"GitHub said: {data['errors']}")
    return data


def merged_prs():
    prs, after = {}, None
    while True:
        page = api("/graphql", {"query": SEARCH, "variables": {"q": MERGED, "after": after}})["data"]["search"]
        for pr in page["nodes"]:
            if pr.get("url"):
                prs[pr["url"]] = pr
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    if not prs:
        sys.exit("The search found no merged PRs, so nothing was changed.")
    return list(prs.values())


def title(pr):
    if pr["url"] in TITLES:
        return TITLES[pr["url"]]
    raw = re.sub(r"\s*\(#\d+\)$", "", pr["title"].strip())
    text = re.sub(r"^(?:\[[^\]]+\]\s*|[a-z]+(?:\([^)]*\))?!?:\s*)", "", raw)
    if text != raw:
        text = text[:1].upper() + text[1:]
    parts = text.split("`")
    parts[::2] = [p.replace("<", "&lt;") for p in parts[::2]]
    return "`".join(parts)


def merged_list(prs):
    by_project = {}
    for pr in prs:
        by_project.setdefault(pr["repository"]["nameWithOwner"], []).append(pr)
    lines = []
    for name in sorted(by_project, key=str.lower):
        items = sorted(by_project[name], key=lambda pr: pr["number"])
        links = " · ".join(f"[{title(pr)}]({pr['url']})" for pr in items)
        lines.append(f"- **[{name}]({items[0]['repository']['url']})** · {links}")
    return "\n\n" + "\n".join(lines) + "\n\n"


def languages(prs):
    counts = {}
    for pr in prs:
        language = (pr["repository"]["primaryLanguage"] or {}).get("name")
        group = LANGUAGES.get(language, "Other")
        counts[group] = counts.get(group, 0) + 1
    parts = sorted(counts.items(), key=lambda kv: (kv[0] == "Other", -kv[1], kv[0]))
    if len(parts) > charts.SERIES:
        keep = parts[: charts.SERIES - 1]
        parts = keep + [("Other", sum(n for _, n in parts[charts.SERIES - 1:]))]
    return parts


def picture(stem, alt):
    return (
        "\n<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="assets/{stem}-dark.svg" />\n'
        f'  <img src="assets/{stem}-light.svg" alt="{html.escape(alt)}" />\n'
        "</picture>\n"
    )


def anchor():
    release = next(r for r in api(f"/repos/{ANCHOR}/releases?per_page=10") if not r["draft"])
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["git", "clone", "--quiet", "--depth", "1", f"https://github.com/{ANCHOR}.git", tmp], check=True
        )
        root = Path(tmp)
        modules = len(re.findall(r'^include\(":', (root / "settings.gradle.kts").read_text(), re.M))
        tests = sum(
            len(re.findall(r"^\s*@Test\b", path.read_text(errors="ignore"), re.M)) for path in root.rglob("*.kt")
        )
        decisions = len(list((root / "docs" / "adr").glob("[0-9][0-9][0-9][0-9]-*.md")))
    tag = f"[{release['tag_name']}]({release['html_url']})"
    return {
        "anchor-release": tag + (" (pre-release)" if release["prerelease"] else ""),
        "anchor-modules": str(modules),
        "anchor-tests": f"{tests // 10 * 10}+",
        "anchor-adrs": f"[{decisions} decision records](https://github.com/{ANCHOR}/tree/main/docs/adr)",
    }


def put(text, name, value):
    marker = re.compile(rf"(<!-- auto:{name} -->)(.*?)(<!-- /auto:{name} -->)", re.S)
    if not marker.search(text):
        sys.exit(f"README.md lost its auto:{name} markers.")
    return marker.sub(lambda m: m.group(1) + value + m.group(3), text, count=1)


def main():
    prs = merged_prs()
    projects = len({pr["repository"]["nameWithOwner"] for pr in prs})
    parts = languages(prs)
    last = (str(len(prs)), "PRs merged upstream", f"{projects} projects, every one public")
    charts_changed = charts.write(charts.WORK + [last], parts)

    split_alt = ", ".join(f"{name.replace('&', 'and')} {n}" for name, n in parts)
    updates = {
        "numbers-chart": picture("numbers", f"{charts.WORK_ALT} {len(prs)} PRs merged upstream across {projects} projects."),
        "oss-chart": picture("oss", f"Merged upstream PRs by language: {split_alt}. {len(prs)} in total."),
        "merged-list": merged_list(prs),
        **anchor(),
    }
    before = README.read_text()
    after = before
    for name, value in updates.items():
        after = put(after, name, value)
    if after != before or charts_changed:
        today = datetime.now(ZoneInfo("Asia/Kolkata"))
        after = put(after, "date", f"{today.day} {today:%b %Y}")
        README.write_text(after)
        print(f"Updated: {len(prs)} merged PRs across {projects} projects.")
    else:
        print("Nothing changed.")


TOKEN = token()

if __name__ == "__main__":
    main()
