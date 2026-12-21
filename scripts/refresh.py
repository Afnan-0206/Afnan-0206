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
    # Public only, including my own projects. Search pages are capped at 1,000.
    query = f"author:{USER} is:pr is:public is:{state}"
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


def repository(pr):
    name = pr["repository_url"].split("/repos/")[1]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", name):
        raise ValueError("Unexpected repository name")
    return name


def own(name):
    return name.split("/")[0].casefold() == USER.casefold()


def linked_closed_issues(merged):
    # Count distinct, currently closed public issues explicitly linked for closure.
    # A mention or a diagnostic PR by itself does not count as a fix.
    query = """
    query($ids: [ID!]!, $cursor: String) {
      nodes(ids: $ids) {
        ... on PullRequest {
          closingIssuesReferences(first: 30, after: $cursor) {
            nodes { id closed repository { visibility } }
            pageInfo { hasNextPage endCursor }
          }
        }
      }
    }"""
    ids = [p["node_id"] for p in merged]
    batches = [(ids[i:i+30], None) for i in range(0, len(ids), 30)]
    closed = set()
    while batches:
        batch, cursor = batches.pop()
        payload = {"query": query, "variables": {"ids": batch, "cursor": cursor}}
        req = Request("https://api.github.com/graphql", data=json.dumps(payload).encode(),
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                               "Content-Type": "application/json"})
        with urlopen(req, timeout=30) as response:
            result = json.load(response)
        if result.get("errors"):
            raise ValueError("GitHub could not read linked issues")
        for node_id, pr in zip(batch, result["data"]["nodes"], strict=True):
            refs = pr["closingIssuesReferences"]
            for issue in refs["nodes"]:
                if issue["closed"] and issue["repository"]["visibility"] == "PUBLIC":
                    closed.add(issue["id"])
            info = refs["pageInfo"]
            if info["hasNextPage"]:
                batches.append(([node_id], info["endCursor"]))
    return len(closed)


def replace_section(text, key, content):
    start, end = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
    before, rest = text.split(start)
    _, after = rest.split(end)
    return before + start + content + end + after


all_merged = prs("merged")
counts = collections.Counter(repository(p) for p in all_merged)
merged = [p for p in all_merged if not own(repository(p))]
opened = [p for p in prs("open") if not own(repository(p))]
closed_count = linked_closed_issues(all_merged)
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
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 140" width="1080" height="140" font-family="Georgia,serif">',
       '<rect width="1080" height="140" rx="6" fill="#f5e6c9"/>']
for i, (label, value) in enumerate([("Merged PRs", len(merged)), ("Repos merged into", len(names)),
                                    ("Open PRs", len(opened)), ("Stars earned", stars)]):
    x = 32 + 196 * i
    svg.append(f'<text x="{x}" y="69" font-size="43" font-weight="bold" fill="#25332e">{value}</text>')
    svg.append(f'<text x="{x}" y="103" font-size="20" fill="#43594a">{label}</text>')
for i, k in enumerate(keys):
    h = 4 + round(54 * months[k] / high)
    color = "#ae5336" if months[k] else "#c7b999"
    svg.append(f'<rect x="{818+i*19}" y="{72-h}" width="12" height="{h}" rx="3" fill="{color}"><title>{k} / {months[k]} merged</title></rect>')
svg.append('<text x="815" y="103" font-size="18" fill="#43594a">Merges · last 12 months</text></svg>')
alt = f"{len(merged)} merged PRs across {len(names)} external repositories, {len(opened)} open PRs, {stars} stars on original repositories"
lines = ["#### Contributions to other repositories", "", f"![{alt}](assets/activity.svg)", "",
         "<details>", "<summary>Public merges by repository</summary>", ""]
for mine, label in [(False, "External repositories"), (True, "My repositories")]:
    lines += [f"| {label} | Merged PRs |", "| --- | ---: |"]
    for repo, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0].casefold())):
        if own(repo) == mine:
            query = urlencode({"q": f"is:pr is:merged author:{USER}"})
            lines.append(f"| [{repo}](https://github.com/{repo}/pulls?{query}) | {count} |")
    lines.append("")
lines += ["The issue count includes distinct public issues that are currently closed and linked "
          "for closure by my merged PRs. A PR can link several issues or none.", "",
          "</details>", "", "**Latest external merges**", ""]
for pr in merged[:3]:
    repo = repository(pr)
    number = int(pr["number"])
    date = pr["pull_request"]["merged_at"][:10]
    lines.append(f"- [{repo} #{number}](https://github.com/{repo}/pull/{number}) · {date}")
summary = (f"\n[**{len(all_merged)} merged PRs**](https://github.com/search?"
           + urlencode({"q": f"author:{USER} is:pr is:public is:merged", "type": "pullrequests"})
           + f") across **{len(counts)} public repositories** · **{closed_count} linked issues closed**\n")
readme = Path("README.md")
text = replace_section(readme.read_text(encoding="utf8"), "merge-summary", summary)
text = replace_section(text, "dagu", str(counts["dagucloud/dagu"]))
text = replace_section(text, "entire", str(counts["entireio/entire-graph"]))
text = replace_section(text, "activity", "\n" + "\n".join(lines) + "\n")
Path("assets/activity.svg").write_text("\n".join(svg) + "\n", encoding="utf8", newline="\n")
readme.write_text(text, encoding="utf8", newline="\n")
print(summary, alt)
