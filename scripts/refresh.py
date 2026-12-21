"""Refresh public GitHub activity. No third-party services or dependencies."""
import collections
import datetime as dt
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USER = "Afnan-0206"


def get(path, **params):
    headers = {"Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    req = Request("https://api.github.com/" + path + "?" + urlencode(params), headers=headers)
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def prs(state):
    query = f"author:{USER} is:pr is:public -user:{USER} is:{state}"
    results = {}
    for page in range(1, 11):
        data = get("search/issues", q=query, per_page=100, page=page)
        if data["incomplete_results"]:
            raise ValueError("Incomplete search")
        for item in data["items"]:
            results[item["id"]] = item
        if len(results) == data["total_count"]:
            return list(results.values())
    raise ValueError("Search exceeded GitHub pagination limit")


merged = prs("merged")
opened = prs("open")
repos = []
for page in range(1, 101):
    rows = get(f"users/{USER}/repos", type="owner", per_page=100, page=page)
    repos.extend(r for r in rows if not r["fork"] and not r["private"])
    if len(rows) < 100:
        break
stars = sum(r["stargazers_count"] for r in repos)
merged.sort(key=lambda p: p["pull_request"]["merged_at"], reverse=True)
names = {p["repository_url"] for p in merged}
months = collections.Counter(p["pull_request"]["merged_at"][:7] for p in merged)
today = dt.datetime.now(dt.timezone.utc).date()
base = today.year * 12 + today.month - 1
keys = [f"{i // 12}-{i % 12 + 1:02}" for i in range(base - 11, base + 1)]
high = max(1, max(months[k] for k in keys))
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 140" width="1080" height="140" font-family="Arial,sans-serif">',
       '<rect width="1080" height="140" rx="18" fill="#0e192d"/>']
for i, (label, value) in enumerate([("Merged PRs", len(merged)), ("Repos merged into", len(names)),
                                    ("Open PRs", len(opened)), ("Stars earned", stars)]):
    x = 32 + 196 * i
    svg.append(f'<text x="{x}" y="69" font-size="43" font-weight="bold" fill="#66f8d2">{value}</text>')
    svg.append(f'<text x="{x}" y="103" font-size="19" fill="#d4e4ff">{label}</text>')
for i, k in enumerate(keys):
    h = 4 + round(54 * months[k] / high)
    color = "#9aabff" if months[k] else "#344665"
    svg.append(f'<rect x="{818+i*19}" y="{72-h}" width="12" height="{h}" rx="3" fill="{color}"><title>{k} / {months[k]} merged</title></rect>')
svg.append('<text x="815" y="103" font-size="18" fill="#d4e4ff">Merges · last 12 months</text></svg>')
alt = f"{len(merged)} merged PRs across {len(names)} external repositories, {len(opened)} open PRs, {stars} stars on original repositories"
lines = [f"![{alt}](assets/activity.svg)", "", "**Recently merged**", ""]
for pr in merged[:3]:
    repo = pr["repository_url"].split("/repos/")[1]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("Unexpected repository name")
    number = int(pr["number"])
    date = pr["pull_request"]["merged_at"][:10]
    lines.append(f"- [{repo} #{number}](https://github.com/{repo}/pull/{number}) · {date}")
readme = Path("README.md")
before, rest = readme.read_text(encoding="utf8").split("<!-- activity:start -->")
_, after = rest.split("<!-- activity:end -->")
block = "\n".join(lines)
Path("assets/activity.svg").write_text("\n".join(svg) + "\n", encoding="utf8")
readme.write_text(before + "<!-- activity:start -->\n" + block + "\n<!-- activity:end -->" + after, encoding="utf8")
print(alt)
