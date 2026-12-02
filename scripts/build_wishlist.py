#!/usr/bin/env python3
"""Rebuild WISHLIST.md and wishlist.json from open issues labelled `wish`.

Run by .github/workflows/wishlist.yml. Standard library only: no install step
and nothing to keep in sync.
"""

import json
import os
import re
import urllib.request

API = "https://api.github.com"
LABEL = "wish"

FIELDS = {
    "outcome": "What should the model be able to do?",
    "area": "Area",
    "who": "Who is waiting on it?",
    "test": "How would you know it works?",
    "note": "Anything else",
}

AREA_ORDER = [
    "Robotics",
    "Audio",
    "Vision",
    "Language",
    "Memory",
    "Tool use",
    "Agents",
    "Long context",
    "Animals",
    "Other",
]


def request(url):
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "wishlist-builder",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def open_issues(repo):
    page = 1
    while True:
        batch = request(
            f"{API}/repos/{repo}/issues"
            f"?state=open&labels={LABEL}&per_page=100&page={page}"
        )
        batch = [item for item in batch if "pull_request" not in item]
        yield from batch
        if len(batch) < 100:
            return
        page += 1


def field(body, label):
    pattern = rf"^###\s+{re.escape(label)}\s*\n+(.*?)(?=\n###\s|\Z)"
    match = re.search(pattern, body or "", re.S | re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if value == "_No response_":
        return ""
    return " ".join(value.split())


def sort_key(wish):
    area = wish["area"]
    rank = AREA_ORDER.index(area) if area in AREA_ORDER else len(AREA_ORDER)
    return (rank, area.lower(), -wish["support"], wish["created_at"])


def render(wishes):
    total = sum(wish["support"] for wish in wishes)
    lines = [
        "# Model Wishlist",
        "",
        (
            f"Built from {len(wishes)} open issues labelled `wish`, with {total} "
            "thumbs up between them. To add a wish, open an issue. To support "
            "one, add 👍 to its issue. Entries are in English."
        ),
        "",
    ]
    if not wishes:
        lines.append("No wishes yet.")
        lines.append("")
        return "\n".join(lines)

    current = None
    for wish in wishes:
        if wish["area"] != current:
            current = wish["area"]
            lines.append(f"## {current}")
            lines.append("")
        number = wish["url"].rsplit("/", 1)[-1]
        lines.append(
            f"- {wish['outcome']} "
            f"([#{number}]({wish['url']}) · 👍 {wish['support']})"
        )
        for key in ("who", "test", "note"):
            if wish[key]:
                lines.append(f"  - {key}: {wish[key]}")
        lines.append("")
    return "\n".join(lines)


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    wishes = []
    for issue in open_issues(repo):
        body = issue.get("body") or ""
        outcome = field(body, FIELDS["outcome"])
        if not outcome:
            outcome = issue["title"].removeprefix("wish:").strip()
        if not outcome:
            continue
        wishes.append(
            {
                "id": f"issue-{issue['number']}",
                "area": field(body, FIELDS["area"]) or "Other",
                "outcome": outcome,
                "who": field(body, FIELDS["who"]),
                "test": field(body, FIELDS["test"]),
                "note": field(body, FIELDS["note"]),
                "support": (issue.get("reactions") or {}).get("+1", 0),
                "url": issue["html_url"],
                "created_at": issue["created_at"],
            }
        )
    wishes.sort(key=sort_key)

    with open("WISHLIST.md", "w", encoding="utf-8") as handle:
        handle.write(render(wishes))

    document = {
        "repository": f"https://github.com/{repo}",
        "count": len(wishes),
        "wishes": wishes,
    }
    with open("wishlist.json", "w", encoding="utf-8") as handle:
        json.dump(document, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
