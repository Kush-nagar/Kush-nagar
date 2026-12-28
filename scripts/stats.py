"""Live stats. Reads GitHub, then draws stats-city.gif and stats-code.png.

    python stats.py            fetch fresh numbers (needs GITHUB_TOKEN), save them, draw
    python stats.py --offline  draw from the last saved numbers
"""
import collections, datetime as dt, json, sys, urllib.request
from zoneinfo import ZoneInfo
from px import *

USER, ZONE = "Kush-nagar", ZoneInfo("America/Chicago")
DATA = os.path.join(OUT, "stats.json")
SKIP = {"Jupyter Notebook", "CMake", "Mako", "Batchfile", "Dockerfile", "HTML"}   # charts saved in notebooks and generated files

# ------------------------------------------------------------------ data
def api(path, body=None):
    q = urllib.request.Request("https://api.github.com/" + path, data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json", "Content-Type": "application/json"})
    with urllib.request.urlopen(q, timeout=30) as r: return json.load(r)

def fetch():
    g = api("graphql", {"query": '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' % USER})
    cal = g["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = {d["date"]: d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]}
    langs, hours, stars = collections.Counter(), [0] * 24, 0
    repos = [r for r in api(f"users/{USER}/repos?per_page=100") if not r["fork"] and r["name"] != USER]
    for r in repos:
        stars += r["stargazers_count"]; langs.update(api(f"repos/{USER}/{r['name']}/languages"))
        for page in range(1, 11):
            try: cs = api(f"repos/{USER}/{r['name']}/commits?author={USER}&per_page=100&page={page}")
            except urllib.error.HTTPError as e:
                if e.code == 409: break          # empty repository
                raise
            for c in cs: hours[dt.datetime.fromisoformat(c["commit"]["author"]["date"].replace("Z", "+00:00")).astimezone(ZONE).hour] += 1
            if len(cs) < 100: break
    return dict(total=cal["totalContributions"], days=days, langs=dict(langs), hours=hours, repos=len(repos), stars=stars)

def streaks(days):
    v = [days[k] for k in sorted(days)]; best = run = 0
    for n in v: run = run + 1 if n else 0; best = max(best, run)
    tail = v[:-1] if v and not v[-1] else v      # today still counts as open
    cur = 0
    for n in reversed(tail):
        if not n: break
        cur += 1
    return cur, best

# ------------------------------------------------------------------ frame
def panel(w, h_, title, col="flame", bg="ink"):
    c = Cv(w, h_, bg); c.box(0, 0, w, h_, "maroon")
    for x, y in ((0, 0), (w - 5, 0), (0, h_ - 5), (w - 5, h_ - 5)):
        c.r(x, y if y == 0 else h_ - 1, 5, 1, col); c.r(x if x == 0 else w - 1, y, 1, 5, col)
    c.t(9, 8, title, col, "mid"); return c

FLAME = ["....#....", "...##....", "...###...", "..####.#.", ".#####.##", ".########", "##+++####", "##+..+###", "#+....+##", ".#+..+##.", "..#####.."]

# ------------------------------------------------------------------ contribution city
W, H, WEEKS, TW, TH = 420, 196, 18, 8, 4

def city(d):
    days = d["days"]; keys = sorted(days); first = dt.date.fromisoformat(keys[0])
    last = dt.date.fromisoformat(keys[-1]); start = last - dt.timedelta(days=(last.weekday() + 1) % 7 + 7 * (WEEKS - 1))
    cells = []
    for i in range(WEEKS * 7):
        day = start + dt.timedelta(days=i)
        if day <= last: cells.append((i // 7, i % 7, days.get(day.isoformat(), 0), day))
    cur, best = streaks(days); top = max(days, key=lambda k: days[k]); tn = days[top]
    ox, oy = 84, 74
    def pos(w, k): return ox + (w - k) * 10, oy + (w + k) * 5
    def diamond(c, x, y, col, rim=None):
        for j in range(-TH, TH + 1):
            k = (TH - abs(j)) * 2; c.r(x - k, y + j, 2 * k + 1, 1, col)
            if rim: c.px(x - k, y + j, rim); c.px(x + k, y + j, rim)
    ramp = [(1, "maroon", "wine", "brick"), (5, "brick", "maroon", "ember"), (12, "ember", "brick", "coral"), (40, "coral", "ember", "orange"), (10 ** 9, "orange", "ember", "flame")]
    N = 48; frames = []
    for f in range(N):
        c = panel(W, H, "Every day I ship, a tower goes up", "flame")
        for w, k, n, day in sorted(cells, key=lambda t: (t[0] + t[1], t[0])):
            x, y = pos(w, k)
            if not n:
                diamond(c, x, y, "abyss", "deep")
                if (w * 5 + k * 3 + f // 6) % 11 == 0: c.r(x - 2, y, 4, 1, "teal")
                continue
            col_l, col_r, roof = next(t[1:] for t in ramp if n <= t[0])
            hh = round(5 + 9 * math.log2(n + 1)); 
            for i in range(-8, 9):
                off = abs(i) // 2; c.r(x + i, y - hh - off + 4 - 0, 1, hh, col_l if i < 0 else col_r)
            diamond(c, x, y - hh, roof)
            rnd = random.Random(w * 31 + k)
            for j in range(4, hh - 3, 4):
                for i in (-6, -3, 2, 5):
                    if rnd.random() < .55:
                        tw = (rnd.randrange(48) + f) % 48 < 5
                        c.r(x + i, y - hh + j + 4 - abs(i) // 2, 2, 2, "ink" if tw else ("butter" if i < 0 else "flame"))
            if n == tn:
                c.r(x, y - hh - 12, 1, 9, "steel"); c.px(x, y - hh - 13, "pink" if f % 12 < 6 else "maroon"); peak = (x, y - hh)
        if top >= start.isoformat():
            x, y = peak; tag = f"{tn} on {dt.date.fromisoformat(top):%b} {dt.date.fromisoformat(top).day}"; tw = c.tw(tag) + 8
            c.r(x - tw - 8, y - 14, tw, 11, "ink"); c.box(x - tw - 8, y - 14, tw, 11, "cyan"); c.r(x - 8, y - 9, 6, 1, "cyan"); c.t(x - tw - 4, y - 11, tag, "hot")
        # flying car
        u = f / N; cx, cy = -20 + 300 * u, 60 + 34 * u
        if cx < 262: c.r(cx, cy, 11, 3, "smoke"); c.r(cx + 3, cy - 2, 5, 2, "teal"); c.r(cx + 10, cy + 1, 2, 1, "butter"); c.px(cx, cy + 1, "pink"); c.r(cx + 2, cy + 3, 7, 1, "cyan")
        # numbers
        X = 300; c.r(X - 12, 28, 1, 152, "maroon")
        c.t(X, 34, f"{d['total']:,}", "hot", "big"); c.t(X, 70, "contributions, last 12 months", "steel")
        for j, row in enumerate(FLAME):
            for i, ch in enumerate(row):
                if ch != ".": c.px(X + i + (1 if f % 8 < 4 and j < 3 else 0), 90 + j, "flame" if ch == "+" else "orange")
        c.t(X + 15, 90, f"{cur} day{'s' if cur != 1 else ''}", "flame", "mid"); c.t(X, 106, "current streak", "steel")
        c.t(X, 120, f"{best} days", "cyan", "mid"); c.t(X, 136, "longest streak", "steel")
        c.t(X, 150, f"{d['repos']} repos", "pink", "mid"); c.t(X, 166, "public projects", "steel")
        c.t(10, H - 13, f"Last {WEEKS} weeks, one tile per day", "steel")
        frames.append(c)
    gif(frames, "stats-city.gif", fps=8)

# ------------------------------------------------------------------ languages and hours
LC = {"Python": "flame", "Dart": "cyan", "TypeScript": "teal", "JavaScript": "orange", "Java": "ember", "C#": "grass", "C++": "pink", "CSS": "rose", "PowerShell": "steel"}

def code(d):
    c = panel(420, 126, "Code by language", "cyan"); L = [(k, v) for k, v in sorted(d["langs"].items(), key=lambda t: -t[1]) if k not in SKIP]
    tot = sum(v for _, v in L); head = L[:5]; rest = tot - sum(v for _, v in head)
    rows = head + ([("Other", rest)] if rest else []); y = 28
    for k, v in rows:
        p = v / tot; col = LC.get(k, "grey"); c.t(10, y + 2, k, "hot"); c.r(62, y, 104, 9, "plum")
        n = round(p * 104 / max(v / tot for _, v in rows))
        for i in range(0, n, 4): c.r(62 + i, y, min(3, n - i), 9, col)
        c.t(172, y + 2, f"{p * 100:.0f}%" if p >= .01 else "<1%", col); y += 15
    c.r(204, 10, 1, 106, "maroon"); c.t(214, 8, "When I commit", "pink", "mid")
    m = max(d["hours"]) or 1; peak = d["hours"].index(m); base = 104
    for i, n in enumerate(d["hours"]):
        x = 214 + i * 8; hh = round(n / m * 62); c.r(x, base, 6, 1, "maroon")
        for j in range(0, hh, 3): c.r(x, base - 2 - j, 6, 2, "hot" if i == peak else mix(C["rose"], C["flame"], j / 62))
    for i, t in ((0, "12am"), (6, "6am"), (12, "noon"), (18, "6pm")): c.t(214 + i * 8, 109, t, "steel")
    t = f"busiest at {(peak - 1) % 12 + 1}{'am' if peak < 12 else 'pm'}"; c.t(412 - c.tw(t), 28 if peak < 14 else 28, t, "hot")
    still(c, "stats-code.png")

if __name__ == "__main__":
    if "--offline" in sys.argv: d = json.load(open(DATA))
    else:
        d = fetch(); json.dump(d, open(DATA, "w"))
    city(d); code(d)
