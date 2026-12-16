import datetime
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

API = "https://api.github.com"
USER = os.environ.get("GH_USER", "pcrespan")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path(__file__).resolve().parent.parent / "assets"

EXCLUDE_LANGS = {"Jupyter Notebook"}

CARD_W, CARD_H = 420, 230

FONT = "SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"
SERIF = "'Didot', 'Bodoni 72', Georgia, 'Times New Roman', serif"

THEMES = {
    "": dict(  # default (gruvbox)
        bg="#282828", border="#504945", fg="#ebdbb2", gray="#928374", title="#fe8019", val="#fabd2f",
        bars=["#fe8019", "#fabd2f", "#b8bb26", "#8ec07c", "#83a598", "#d3869b", "#fb4934"],
        levels=["#3c3836", "#6b4a1e", "#b57614", "#d79921", "#fabd2f"],
        font=FONT, tfont=FONT, radius=10, bar=None, upper=False, spacing=0, tsize=15),
    "wallstreet": dict(
        bg="#0b1220", border="#2b3652", fg="#e8e4d8", gray="#8a93a6", title="#d4af37", val="#f1e3b0",
        bars=["#d4af37", "#b8c0cc", "#5b7db1", "#4a9b8e", "#a06a3b", "#8c3b4a", "#7d9a6f"],
        levels=["#162038", "#4f4220", "#86702f", "#c9a45c", "#f3dc94"],
        font=SERIF, tfont=SERIF, radius=4, bar=None, upper=True, spacing=2.2, tsize=13),
    "bloomberg": dict(
        bg="#000000", border="#2a2d31", fg="#ffffff", gray="#8c929b", title="#000000", val="#ffffff",
        bars=["#ffd400", "#4af6c3", "#4aa8ff", "#ff433d", "#8fa3b8", "#e6e9ee", "#3b5bdb"],
        levels=["#141414", "#3a3d42", "#6b7078", "#a9afb8", "#e6e9ee"],
        font=FONT, tfont=FONT, radius=0, bar="#e6e9ee", upper=True, spacing=0.5, tsize=14),
    "engineering": dict(
        bg="#0e0f11", border="#3a3f47", fg="#ffffff", gray="#8c929b", title="#e6e9ee", val="#ffffff",
        bars=["#ffd400", "#e6e9ee", "#8fa3b8", "#4af6c3", "#ff433d", "#6b7280", "#b8860b"],
        levels=["#1a1c20", "#4a3f0a", "#85710a", "#c4a506", "#ffd400"],
        font=FONT, tfont=FONT, radius=0, bar=None, upper=True, spacing=1.5, tsize=13),
}
T = THEMES[""]

if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", USER):
    sys.exit("GH_USER is not a valid GitHub username")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **kw):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def call(path, payload=None):
    headers = {"Accept": "application/vnd.github+json",
               "User-Agent": "profile-stats-script"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(API + path, data=data, headers=headers)
    with _opener.open(req, timeout=20) as resp:
        return json.load(resp)


def fetch():
    user = call(f"/users/{USER}")
    repos, page = [], 1
    while page <= 5:
        chunk = call(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"]]

    langs = {}
    for r in own:
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", r["full_name"]):
            continue
        for lang, n in call(f"/repos/{r['full_name']}/languages").items():
            if lang not in EXCLUDE_LANGS:
                langs[lang] = langs.get(lang, 0) + n

    contrib = None
    if TOKEN:
        q = ('query($u:String!){user(login:$u){contributionsCollection{'
             'totalCommitContributions totalPullRequestContributions '
             'totalIssueContributions restrictedContributionsCount '
             'contributionCalendar{totalContributions weeks{contributionDays{contributionCount date weekday}}}}}}')
        res = call("/graphql", {"query": q, "variables": {"u": USER}})
        contrib = res["data"]["user"]["contributionsCollection"]

    return {
        "repos": len(own),
        "stars": sum(r["stargazers_count"] for r in own),
        "forks": sum(r["forks_count"] for r in own),
        "followers": user["followers"],
        "contrib": contrib,
        "langs": langs,
    }


def card(width, height, title, body, color=None):
    bar = (f'<rect width="{width}" height="42" fill="{color or T["bar"]}"/>' if T["bar"] else "")
    accent = (f'<line x1="20" y1="1.5" x2="{width-20}" y2="1.5" stroke="{T["title"]}" stroke-width="1.5"/>'
              if T["upper"] and not T["bar"] else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<style>
text{{font-family:{T["font"]};}}
.t{{font-family:{T["tfont"]};font-size:{T["tsize"]}px;font-weight:700;letter-spacing:{T["spacing"]}px;fill:{T["title"]}}}
.l{{font-size:13px;fill:{T["gray"]}}}
.v{{font-size:13px;font-weight:700;fill:{T["val"]}}}
.p{{font-size:12px;fill:{T["fg"]}}}
.row{{opacity:0;animation:in .6s ease-out forwards}}
@keyframes in{{from{{opacity:0;transform:translateX(-8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.row{{animation:none;opacity:1}}}}
</style>
<clipPath id="frame"><rect width="{width}" height="{height}" rx="{T["radius"]}"/></clipPath>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="{T["radius"]}" fill="{T["bg"]}" stroke="{T["border"]}"/>
<g clip-path="url(#frame)">{bar}</g>
{accent}
{body}
</svg>
'''


def combine(left, right):
    """Two 420px cards side by side in one 860px SVG, so the pair is exactly as wide as the section bars."""
    inner = lambda svg: svg[svg.index(">") + 1:svg.rindex("</svg>")]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{CARD_H}" viewBox="0 0 860 {CARD_H}" role="img" '
            f'aria-label="GitHub stats and top languages for {USER}">'
            f'<svg x="0" width="{CARD_W}" height="{CARD_H}" viewBox="0 0 {CARD_W} {CARD_H}">{inner(left)}</svg>'
            f'<svg x="{860 - CARD_W}" width="{CARD_W}" height="{CARD_H}" viewBox="0 0 {CARD_W} {CARD_H}">{inner(right)}</svg></svg>\n')


def ttl(text):
    return text.upper() if T["upper"] else text


def stats_svg(d):
    rows = [("Public repos", d["repos"]), ("Stars earned", d["stars"]),
            ("Forks", d["forks"]), ("Followers", d["followers"])]
    if d["contrib"]:
        c = d["contrib"]
        rows += [("Commits (12 mo)", c["totalCommitContributions"] + c["restrictedContributionsCount"]),
                 ("Pull requests (12 mo)", c["totalPullRequestContributions"]),
                 ("Issues (12 mo)", c["totalIssueContributions"])]
    w, h = CARD_W, CARD_H
    body = [f'<text x="20" y="32" class="t">{escape(ttl(f"GitHub stats / {USER}"))}</text>',
            f'<line x1="20" y1="42" x2="{w-20}" y2="42" stroke="{T["border"]}"/>']
    top, pad, gap_max = 42, 26, 34
    gap = min(gap_max, (h - top - 2 * pad) / max(len(rows) - 1, 1))
    first = top + (h - top - gap * (len(rows) - 1)) / 2 + 4
    for i, (label, val) in enumerate(rows):
        y = first + gap * i
        body.append(f'<g class="row" style="animation-delay:{i*0.12:.2f}s">'
                    f'<rect x="20" y="{y-9}" width="8" height="8" fill="{T["bars"][i % len(T["bars"])]}"/>'
                    f'<text x="38" y="{y}" class="l">{escape(label)}</text>'
                    f'<text x="{w-20}" y="{y}" class="v" text-anchor="end">{escape(str(val))}</text></g>')
    return card(w, h, f"GitHub stats for {USER}", "\n".join(body), T.get("c_stats")), h


def langs_svg(d):
    total = sum(d["langs"].values()) or 1
    top = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:7]
    w, bar_x, bar_w = CARD_W, 20, 380
    body = [f'<text x="20" y="32" class="t">{ttl("Languages")}</text>',
            f'<clipPath id="bar"><rect x="{bar_x}" y="48" width="{bar_w}" height="10" rx="{0 if T["radius"] == 0 else 5}"/></clipPath>',
            f'<g clip-path="url(#bar)"><rect x="{bar_x}" y="48" width="{bar_w}" height="10" fill="{T["border"]}"/>']
    x = bar_x
    for i, (_, n) in enumerate(top):
        seg = bar_w * n / total
        body.append(f'<rect x="{x:.1f}" y="48" width="{seg:.1f}" height="10" fill="{T["bars"][i % len(T["bars"])]}"/>')
        x += seg
    body.append('</g>')
    for i, (lang, n) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 20 + col * 200, 86 + row * 24
        body.append(f'<g class="row" style="animation-delay:{i*0.12:.2f}s">'
                    f'<circle cx="{lx+4}" cy="{ly-4}" r="4" fill="{T["bars"][i % len(T["bars"])]}"/>'
                    f'<text x="{lx+16}" y="{ly}" class="p">{escape(lang)} '
                    f'<tspan fill="{T["gray"]}">{100*n/total:.1f}%</tspan></text></g>')
    return card(w, CARD_H, f"Top languages for {USER}", "\n".join(body), T.get("c_stats"))


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def contributions_svg(cal, placeholder=False):
    weeks = cal["weeks"]
    counts = [int(day["contributionCount"]) for wk in weeks for day in wk["contributionDays"]]
    peak = max(counts + [1])
    total = int(cal["totalContributions"])
    w, h, cell, pitch, left, top = 860, 200, 12, 15, 34, 58
    if T["bar"]:
        h, top = h + 20, top + 20

    def level(n):
        if n <= 0:
            return 0
        ratio = n / peak
        return 1 if ratio <= .25 else 2 if ratio <= .5 else 3 if ratio <= .75 else 4

    title = "Contributions" if placeholder else f"{total} contributions in the last year"
    body = [f'<text x="20" y="32" class="t">{escape(ttl(title))}</text>']
    last_label = -9
    for i, wk in enumerate(weeks):
        days = wk["contributionDays"]
        if not days:
            continue
        date = days[0]["date"]
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            raise ValueError("unexpected date format")
        month = int(date[5:7])
        prev = weeks[i - 1]["contributionDays"][0]["date"] if i else None
        if i - last_label >= 3 and (prev is None or int(prev[5:7]) != month):
            body.append(f'<text x="{left + i * pitch}" y="{top - 8}" class="l" style="font-size:10px">{MONTHS[month - 1]}</text>')
            last_label = i
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        body.append(f'<text x="{left - 8}" y="{top + row * pitch + 10}" class="l" style="font-size:10px" text-anchor="end">{name}</text>')
    for i, wk in enumerate(weeks):
        cells = []
        for day in wk["contributionDays"]:
            n, date, wd = int(day["contributionCount"]), day["date"], int(day["weekday"])
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) or not 0 <= wd <= 6:
                raise ValueError("unexpected calendar data")
            tip = "" if placeholder else f"<title>{n} contributions on {date}</title>"
            cells.append(f'<rect x="{left + i * pitch}" y="{top + wd * pitch}" width="{cell}" height="{cell}" rx="2" fill="{T["levels"][level(n)]}">{tip}</rect>')
        body.append(f'<g class="row" style="animation-delay:{i * 0.015:.3f}s">{"".join(cells)}</g>')
    ly = top + 7 * pitch + 22
    lx = w - 20 - (5 * 15 + 70)
    body.append(f'<text x="{lx}" y="{ly + 9}" class="l" style="font-size:10px">Less</text>')
    for n, col in enumerate(T["levels"]):
        body.append(f'<rect x="{lx + 32 + n * 15}" y="{ly}" width="{cell}" height="{cell}" rx="2" fill="{col}"/>')
    body.append(f'<text x="{lx + 32 + 5 * 15 + 4}" y="{ly + 9}" class="l" style="font-size:10px">More</text>')
    return card(w, h, title, "\n".join(body), T.get("c_contrib"))


def placeholder_calendar():
    rnd = random.Random(3)
    today = datetime.date.today()
    start = today - datetime.timedelta(days=today.weekday() + 1 + 52 * 7)
    weeks = []
    for i in range(53):
        days = []
        for wd in range(7):
            day = start + datetime.timedelta(days=i * 7 + wd)
            if day <= today:
                days.append({"contributionCount": rnd.choice([0, 0, 0, 1, 2, 3, 5, 8]), "date": day.isoformat(), "weekday": wd})
        weeks.append({"contributionDays": days})
    return {"totalContributions": 0, "weeks": weeks}


def main():
    global T
    placeholder = "--placeholder" in sys.argv
    d = None if placeholder else fetch()
    for name, theme in THEMES.items():
        T = theme
        out = OUT / name if name else OUT
        out.mkdir(parents=True, exist_ok=True)
        if placeholder:
            (out / "contributions.svg").write_text(contributions_svg(placeholder_calendar(), placeholder=True), encoding="utf-8")
            continue
        stats, _ = stats_svg(d)
        (out / "stats.svg").write_text(stats, encoding="utf-8")
        (out / "langs.svg").write_text(langs_svg(d), encoding="utf-8")
        if name:
            (out / "stats-langs.svg").write_text(combine(stats, langs_svg(d)), encoding="utf-8")
        if d["contrib"]:
            (out / "contributions.svg").write_text(contributions_svg(d["contrib"]["contributionCalendar"]), encoding="utf-8")
    if placeholder:
        print("ok: placeholder contribution graphs written")
    else:
        print(f"ok: {d['repos']} repos, {len(d['langs'])} languages, contributions={'yes' if d['contrib'] else 'no (no token)'}")


if __name__ == "__main__":
    try:
        main()
    except (urllib.error.URLError, KeyError, ValueError) as e:
        sys.exit(f"failed, existing assets left untouched: {e}")
