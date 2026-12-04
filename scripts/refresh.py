"""Refresh the profile README's live blocks: recent public activity and the weekly experiment.

Stdlib only. Both blocks are computed before the README is written, so an API
failure leaves the last good version in place.
"""
import datetime
import json
import os
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
USER = os.environ.get("PROFILE_USER", "hsandhu01")

EVENT_LABELS = {
    "PushEvent": "Pushed code",
    "ReleaseEvent": "Published a release",
    "CreateEvent": "Created a ref",
    "PullRequestEvent": "Pull request activity",
}

# (title, prompt, [(link text, url), ...]) — rotates weekly.
EXPERIMENTS = [
    (
        "What happens when you remove the moon?",
        "Open **Old Brass Brains**, choose San Francisco, and disengage a wheel. "
        "Each wheel contributes one harmonic to the sum. Watch the trace change.",
        [
            ("Enter the experiment ↗", "https://hsandhu01.github.io/old-brass-brains/"),
            ("Inspect the prediction tests", "https://github.com/hsandhu01/old-brass-brains/blob/main/test/predict.test.ts"),
        ],
    ),
    (
        "Give an imaginary bird a voice",
        "Open the syrinx pad in **Aviarium** and change tension while keeping pressure steady. "
        "Listen for the pitch change.",
        [
            ("Enter the experiment ↗", "https://hsandhu01.github.io/aviarium/"),
            ("Inspect the source", "https://github.com/hsandhu01/aviarium"),
        ],
    ),
    (
        "Replay a business decision",
        "Play a seeded market in **Venture Lab**, then open the flight recorder and rebuild "
        "every day from the same seed and decisions.",
        [
            ("Enter the experiment ↗", "https://hsandhu01.github.io/venture-lab-portfolio/"),
            ("Inspect the source", "https://github.com/hsandhu01/venture-lab-portfolio"),
        ],
    ),
]


def get_json(url: str):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "engineering-observatory"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def activity_block(events) -> str:
    rows, seen = [], set()
    for event in events:
        repo, kind = event["repo"]["name"], event["type"]
        if kind not in EVENT_LABELS or repo in seen or repo == f"{USER}/{USER}":
            continue
        seen.add(repo)
        rows.append(f"- {event['created_at'][:10]} · {EVENT_LABELS[kind]} in [{repo}](https://github.com/{repo})")
        if len(rows) == 4:
            break
    return "\n".join(rows) or "No recent public repository events returned by GitHub."


def experiment_block(today: datetime.date) -> str:
    title, prompt, links = EXPERIMENTS[(today.toordinal() - 1) // 7 % len(EXPERIMENTS)]
    rendered = " · ".join(f"[{text}]({url})" for text, url in links)
    return f"### {title}\n\n{prompt}\n\n{rendered}"


def replace_block(text: str, name: str, content: str) -> str:
    new, count = re.subn(
        rf"<!-- {name}:START -->.*?<!-- {name}:END -->",
        lambda _: f"<!-- {name}:START -->\n{content}\n<!-- {name}:END -->",
        text,
        flags=re.S,
    )
    if count != 1:
        raise RuntimeError(f"Expected exactly one {name} block")
    return new


def main() -> None:
    readme = ROOT / "README.md"
    text = readme.read_text()
    events = get_json(f"https://api.github.com/users/{USER}/events/public?per_page=50")
    text = replace_block(text, "ACTIVITY", activity_block(events))
    text = replace_block(text, "WEEK", experiment_block(datetime.datetime.now(datetime.timezone.utc).date()))
    readme.write_text(text)


if __name__ == "__main__":
    main()
