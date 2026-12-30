"""프로필 README의 통계 그림을 만듭니다. 표준 라이브러리와 gh CLI만 씁니다.

실행: python3 scripts/stats.py <GitHub 아이디>
"""
import collections
import datetime
import json
import pathlib
import subprocess
import sys

LOGIN = sys.argv[1]
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
QUERY = """
query($login: String!, $prs: String!) {
  search(query: $prs, type: ISSUE) { issueCount }
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes { languages(first: 20) { edges { size node { name } } } }
    }
  }
}"""
THEMES = {
    "light": dict(ink="#191919", sub="#666666", grid="#e7e7e7", base="#c2c2c2", bar="#257de0"),
    "dark": dict(ink="#efefef", sub="#9c9c9c", grid="#303030", base="#474747", bar="#338ced"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif"


def fetch():
    run = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={LOGIN}",
         "-f", f"prs=author:{LOGIN} type:pr is:merged is:public"],
        capture_output=True, text=True, check=True)
    return json.loads(run.stdout)["data"]


def last_months(days, count=12):
    """이번 달까지 최근 12개월의 (연, 월, 기여 수)."""
    totals = collections.Counter()
    for day in days:
        totals[day["date"][:7]] += day["contributionCount"]
    year, month = map(int, max(d["date"] for d in days)[:7].split("-"))
    months = []
    for _ in range(count):
        months.append((year, month, totals[f"{year}-{month:02d}"]))
        year, month = (year, month - 1) if month > 1 else (year - 1, 12)
    return months[::-1]


def languages(repos, top=5):
    """언어별 비율. Unity 저장소는 딸려 온 패키지 코드가 대부분이라 뺍니다."""
    sizes = collections.Counter()
    for repo in repos:
        langs = {e["node"]["name"]: e["size"] for e in repo["languages"]["edges"]}
        if "ShaderLab" not in langs:
            sizes.update(langs)
    total = sum(sizes.values()) or 1
    return [(name, size / total * 100) for name, size in sizes.most_common(top)]


def nice_max(value):
    step = 10 ** (len(str(max(value, 1))) - 1)
    return next(m * step for m in (1, 2, 4, 6, 8, 10) if m * step >= value)


def draw(theme, tiles, months, langs):
    t = THEMES[theme]
    out = []

    def text(x, y, value, size, color="ink", weight=400, anchor="start"):
        out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
                   f'fill="{t[color]}" text-anchor="{anchor}">{value}</text>')

    for i, (label, value) in enumerate(tiles):
        text(4 + i * 224, 50, f"{value:,}", 50, weight=700)
        text(4 + i * 224, 84, label, 21, "sub")

    text(4, 152, "Contributions by month", 22, weight=600)
    base, height, left, slot, width = 388, 176, 52, 36.5, 20
    peak = max(m[2] for m in months)
    top = nice_max(peak)
    for tick in (0, top // 2, top):
        y = base - height * tick / top
        out.append(f'<path d="M{left} {y:g}H{left + slot * 12:g}" stroke="{t["base" if tick == 0 else "grid"]}"/>')
        text(left - 10, y + 6, tick, 17, "sub", anchor="end")
    for i, (_, month, value) in enumerate(months):
        x = left + slot * i + (slot - width) / 2
        h = height * value / top
        if value:
            r = min(4, h)
            out.append(f'<path fill="{t["bar"]}" d="M{x:g} {base}v{r - h:g}q0 {-r:g} {r:g} {-r:g}'
                       f'h{width - 2 * r:g}q{r:g} 0 {r:g} {r:g}v{h - r:g}z"/>')
        if value and value == peak:
            text(x + width / 2, base - h - 9, value, 20, weight=700, anchor="middle")
        text(x + width / 2, base + 26, month, 17, "sub", anchor="middle")

    text(540, 152, "Languages", 22, weight=600)
    widest = max((p for _, p in langs), default=1)
    for i, (name, percent) in enumerate(langs):
        y = 196 + i * 48
        w = max(150 * percent / widest, 4)
        text(540, y + 7, name, 20)
        out.append(f'<path fill="{t["bar"]}" d="M664 {y - 9}h{w - 4:g}q4 0 4 4v10q0 4 -4 4h{4 - w:g}z"/>')
        text(664 + w + 10, y + 7, f"{percent:.0f}%", 19)

    label = ", ".join(f"{name} {value:,}" for name, value in tiles)
    label += ". Languages: " + ", ".join(f"{n} {p:.0f}%" for n, p in langs)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 424" role="img" '
            f'aria-label="{label}" font-family="{FONT}"><title>{label}</title>{"".join(out)}</svg>\n')


def main():
    data = fetch()
    calendar = data["user"]["contributionsCollection"]["contributionCalendar"]
    days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
    repos = data["user"]["repositories"]
    tiles = [
        ("Contributions", calendar["totalContributions"]),
        ("Active days", sum(d["contributionCount"] > 0 for d in days)),
        ("Merged PRs", data["search"]["issueCount"]),
        ("Public repos", repos["totalCount"]),
    ]
    months, langs = last_months(days), languages(repos["nodes"])
    for theme in THEMES:
        (OUT / f"stats-{theme}.svg").write_text(draw(theme, tiles, months, langs))
    print(datetime.date.today(), tiles, months, langs)


if __name__ == "__main__":
    main()
