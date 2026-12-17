"""Render public GitHub statistics, calendar and two motion-safe snake variants."""
from collections import Counter
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree
import json
import os
import re

USER = "trananhhai2006"


def fetch(url):
    headers = {"User-Agent": "TAH-public-portfolio", "Accept-Language": "en-US"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=25) as response:
        return response.read()


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.key = None

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "td" and "data-date" in data:
            self.dates[data["id"]] = date.fromisoformat(data["data-date"])
        if tag == "tool-tip":
            self.key = data.get("for")

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.key = None

    def handle_data(self, data):
        match = re.match(r"(No|[0-9,]+) contributions? on ", data.strip())
        if self.key and match:
            n = match[1].replace(",", "")
            self.counts[self.key] = 0 if n == "No" else int(n)


def read_public_data():
    calendar = Calendar()
    calendar.feed(fetch(f"https://github.com/users/{USER}/contributions").decode())
    days = {day: calendar.counts[k] for k, day in calendar.dates.items()}
    if len(days) < 365 or (max(days) - min(days)).days + 1 != len(days):
        raise ValueError("Incomplete contribution calendar")
    repos = []
    page = 1
    while True:
        rows = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}"))
        repos.extend(r for r in rows if not r["private"] and not r["fork"])
        if len(rows) < 100:
            break
        page += 1
    if not repos:
        raise ValueError("No public repositories returned")
    return days, repos


def label(x, y, text, fill, size=18, weight=500):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
            f'font-weight="{weight}">{escape(str(text))}</text>')


def svg(height, bg, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" '
            f'viewBox="0 0 960 {height}" font-family="Arial,sans-serif">'
            f'<title>{title}</title><rect width="960" height="{height}" rx="20" fill="{bg}"/>'
            f'{body}</svg>\n')


def render(days, repos):
    end = max(days)
    last = end if days[end] else end - timedelta(days=1)
    streak = 0
    while days.get(last - timedelta(days=streak), 0):
        streak += 1
    langs = Counter(r["language"] for r in repos if r["language"]).most_common(5)
    stats = [(len(repos), "Public originals"), (sum(r["stargazers_count"] for r in repos), "Stars"),
             (sum(r["forks_count"] for r in repos), "Forks"), (sum(days.values()), "Contributions"),
             (streak, "Streak · days")]
    output = {}
    for theme in ("light", "dark"):
        dark = theme == "dark"
        bg, ink, accent = ("#080F20", "#F8FAFC", "#22D3EE") if dark else ("#F8FAFC", "#080F20", "#4338CA")
        muted = "#94A3B8" if dark else "#172554"
        body = label(32, 35, f"TAH   /   PUBLIC GITHUB     ·     {min(days)}    —    {end}", accent, 18, 700)
        for i, (value, title) in enumerate(stats):
            x = 32 + 184*i
            body += label(x, 90, value, ink, 38, 700) + label(x, 119, title, muted)
        body += label(32, 166, "Primary languages   /   repository count", ink, 20, 700)
        for i, (name, count) in enumerate(langs):
            x = 32 + 184*i
            body += label(x, 203, f"{name}  {count}", muted, 16)
            body += f'<rect x="{x}" y="217" width="{154*count/langs[0][1]:.2f}" height="7" rx="3" fill="{accent}"/>'
        output[f"analytics/stats-v3-{theme}.svg"] = svg(250, bg, "Public repositories and activity", body)
        cells = ""
        points = []
        peak = max(1, max(days.values()))
        start = min(days) - timedelta(days=(min(days).weekday()+1) % 7)
        for day, count in sorted(days.items()):
            week, row = divmod((day-start).days, 7)
            x, y = 31 + week*17, 58 + row*17
            color = accent if count else muted
            alpha = 0.28 + 0.72*(count/peak)**0.5 if count else 0.12
            cells += (f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{color}" '
                      f'opacity="{alpha:.3f}"><title>{day} · {count}</title></rect>')
            points.append((week, row if week%2 == 0 else -row, x+6.5, y+6.5))
        head = label(31, 34, f"TAH   /   ACTIVITY      ·      {sum(n>0 for n in days.values())} active days      ·      peak {peak}", ink, 19, 700)
        output[f"analytics/calendar-v3-{theme}.svg"] = svg(200, bg, "Contribution activity", head+cells)
        route = "M" + " L".join(f"{x} {y}" for _, _, x, y in sorted(points))
        motion = ('<style>@keyframes scan{to{stroke-dashoffset:-1020}}'
                  '@media(prefers-reduced-motion:no-preference){.snake{animation:scan 38s linear infinite}}</style>')
        for length, color, width in [(19, "#4338CA", 13), (12, "#22D3EE", 10), (2, ink, 6)]:
            motion += (f'<path class="snake" d="{route}" fill="none" stroke="{color}" '
                       f'pathLength="1000" stroke-linecap="round" stroke-linejoin="round" '
                       f'stroke-width="{width}" stroke-dasharray="{length} {1020-length}" stroke-dashoffset="0"/>')
        output[f"animations/snake-v3-{theme}.svg"] = svg(200, bg, "Contribution snake", head+cells+motion)
    return output


if __name__ == "__main__":
    assets = render(*read_public_data())
    for content in assets.values():
        ElementTree.fromstring(content)
    for name, content in assets.items():
        path = Path("assets") / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(content, encoding="utf-8")
