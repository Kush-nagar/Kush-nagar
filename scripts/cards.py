"""One animated 200x104 scene per project."""
from px import *
from hero import ball

W, H = 200, 104

def plate(c, title, col="flame", glow="brick"):
    """Title sign along the bottom of every scene."""
    c.r(0, H - 22, W, 22, "ink"); c.r(0, H - 22, W, 1, col)
    c.neon(7, H - 17, title, "hot", glow)

# ---------------------------------------------------------------- Shoulder
def shoulder(f, N=60):
    c = Cv(W, H, "turf")
    for i in range(0, W, 24): c.r(i, 0, 12, 82, mix(C["turf"], C["moss"], .5))
    c.box(6, 6, 188, 62, "grass"); c.r(100, 6, 1, 62, "grass"); c.ring(100, 37, 15, "grass")
    c.box(6, 21, 24, 32, "grass"); c.box(170, 21, 24, 32, "grass")
    pts = [(38, 18), (60, 48), (76, 26), (92, 54), (126, 20), (140, 46), (154, 30), (48, 34), (112, 40), (166, 56)]
    hold = 18 <= f < 48; tt = min(f, 18) if f < 48 else 18 + (f - 48); ph = tt / 30 * math.tau
    P = []
    for i, (x, y) in enumerate(pts):
        X = x + round(6 * math.sin(ph + i * 1.7)); Y = y + round(4 * math.cos(ph + i)); P.append((X, Y))
        c.r(X - 1, Y + 3, 5, 1, "moss"); c.r(X, Y, 3, 4, "cyan" if i % 2 else "flame"); c.r(X, Y - 2, 3, 2, "skin")
    ball(c, P[2][0] + 8, P[2][1] + 3, tt)
    if hold:
        g = max(0, 4 - (f - 18)) * 3; X, Y = P[2][0] + 1, P[2][1] + 1; e = 9 + g
        for sx in (-1, 1):
            for sy in (-1, 1):
                x0, y0 = X + sx * e, Y + sy * e
                c.r(min(x0, x0 - sx * 5), y0, 6, 2, "hot"); c.r(x0 if sx < 0 else x0 - 1, min(y0, y0 - sy * 5), 2, 6, "hot")
        if f > 23:
            msg = "Check your shoulder"[: (f - 23) * 2]
            c.r(X + 16, Y - 12, 86, 15, "ink"); c.r(X + 14, Y - 6, 2, 3, "ink"); c.box(X + 16, Y - 12, 86, 15, "flame"); c.t(X + 20, Y - 7, msg, "hot")
    c.r(0, 72, W, 11, "ink"); c.r(26, 77, 166, 2, "smoke")
    p = min(f, 18) / 18 * 54 if f < 48 else 54 + (f - 48) / 12 * 112
    c.r(26, 77, round(p), 2, "orange"); c.r(26 + round(p) - 1, 75, 3, 6, "hot")
    for m in (54, 96, 138): c.r(26 + m, 74, 1, 8, "cyan")
    if hold: c.r(10, 75, 2, 6, "hot"); c.r(14, 75, 2, 6, "hot")
    else:
        for i in range(4): c.r(10 + i, 75 + i // 1, 1, 7 - 2 * i, "hot")
    plate(c, "Shoulder"); return c

# ---------------------------------------------------------------- Switchboard
def shopfront(c, x, y):
    c.r(x, y, 52, 40, "teal"); c.r(x, y + 33, 52, 7, "steel"); c.r(x + 6, y + 8, 40, 26, "ember"); c.r(x + 6, y + 8, 40, 3, "brick")
    for i in range(0, 40, 8): c.r(x + 6 + i, y + 12, 4, 4, "hot"); c.r(x + 10 + i, y + 12, 4, 4, "flame")
    c.r(x + 9, y + 19, 13, 9, "butter"); c.r(x + 25, y + 18, 7, 16, "wine"); c.r(x + 35, y + 19, 8, 9, "butter")

def switchboard(f, N=60):
    c = Cv(W, H, "plum"); c.r(0, 60, W, 24, "wine"); c.r(0, 60, W, 1, "maroon")
    for x in (24, 124):
        c.r(x - 3, 9, 58, 46, "flame"); c.r(x - 1, 11, 54, 42, "brick")
    c.r(24, 12, 52, 40, h("E9D9BC")); shopfront(c, 124, 12)
    side = -1 if f < 30 else 1; u = f % 30
    X = 100
    c.r(X - 2, 54, 4, 14, "steel"); c.r(X - 14, 68, 28, 4, "steel"); c.r(X - 10, 72, 20, 10, "smoke")
    c.r(X - 10, 40, 20, 14, "smoke"); c.box(X - 10, 40, 20, 14, "steel"); c.r(X, 35, 1, 5, "steel"); c.px(X, 34, "pink")
    e = side * 3
    if u not in (13, 14): c.r(X - 6 + e, 44, 4, 5, "cyan"); c.r(X + 2 + e, 44, 4, 5, "cyan")
    else: c.r(X - 6 + e, 47, 4, 1, "cyan"); c.r(X + 2 + e, 47, 4, 1, "cyan")
    tx = 50 if side < 0 else 150
    if 3 <= u < 14:
        yy = 12 + round((u - 3) / 10 * 38); c.r(tx - 26, yy, 52, 1, "cyan")
    if f >= 14:
        c.r(29, 60, 42, 19, "ink"); c.box(29, 60, 42, 19, "smoke"); c.ct(50, 64, "10", "flame", "mid")
    if f >= 44:
        c.r(129, 60, 42, 19, "ink"); c.box(129, 60, 42, 19, "smoke"); c.ct(150, 64, "5.55", "cyan", "mid")
    plate(c, "Perception Switchboard", "cyan", "deep"); return c

# ---------------------------------------------------------------- PenaltyDuel
def penalty(f, N=72):
    c = Cv(W, H, "ink")
    for y in range(4, 24, 5):
        for x in range((y % 2) * 3, W, 6): c.r(x, y, 3, 3, ["wine", "plum", "maroon"][(x * 7 + y * 3) % 3])
    c.r(0, 26, W, 8, "maroon"); c.r(0, 34, W, 50, "turf"); c.r(0, 34, W, 1, "grass")
    k, u = divmod(f, 24); z = [(2, 0, -1), (0, 1, -1), (1, 0, 1)][k]
    heat = [[.14, .09, .19], [.27, .08, .23]]; gx, gy, zw, zh = 46, 14, 36, 21
    for j in (0, 1):
        for i in (0, 1, 2):
            v = heat[j][i]; col = "wine" if v < .1 else "rose" if v < .16 else "ember" if v < .24 else "orange"
            c.r(gx + i * zw, gy + j * zh, zw, zh, col); c.box(gx + i * zw, gy + j * zh, zw, zh, "plum")
    c.r(gx - 3, gy - 3, 3, zh * 2 + 4, "hot"); c.r(gx + 3 * zw, gy - 3, 3, zh * 2 + 4, "hot"); c.r(gx - 3, gy - 3, zw * 3 + 6, 3, "hot")
    s = min(1, max(0, (u - 7) / 6)); cx = gx + zw * 1.5
    kx = round(cx + z[2] * s * 34); base = gy + zh * 2
    if s < .3:
        b = 1 if u % 4 < 2 else 0
        c.r(kx - 4, base - 18 + b, 8, 11, "flame"); c.r(kx - 2, base - 23 + b, 5, 5, "skin"); c.r(kx - 2, base - 24 + b, 5, 2, "hair")
        c.r(kx - 8, base - 17 + b, 4, 3, "flame"); c.r(kx + 4, base - 17 + b, 4, 3, "flame"); c.r(kx - 4, base - 7 + b, 3, 7 - b, "ink"); c.r(kx + 1, base - 7 + b, 3, 7 - b, "ink")
    else:
        d = z[2]; y = base - 13 - round(4 * math.sin(s * math.pi))
        c.r(kx - 7, y, 14, 7, "flame"); c.r(kx + (7 if d > 0 else -12), y, 5, 5, "skin"); c.r(kx + (12 if d > 0 else -18), y - 1, 6, 3, "flame"); c.r(kx + (-16 if d > 0 else 7), y + 1, 9, 3, "ink")
    tx, ty = gx + zw * (z[0] + .5), gy + zh * (z[1] + .5)
    bx, by = cx + (tx - cx) * s, 76 + (ty - 76) * s; r = 4 if s < .5 else 3
    c.disc(round(bx), round(by), r, "hot"); c.r(round(bx) - 1, round(by) - 1, 2, 2, "ink"); c.px(bx + 2, by + 1, "ink")
    if s == 1 and u % 4 < 2: c.box(gx + z[0] * zw, gy + z[1] * zh, zw, zh, "hot")
    for i, (l, v) in enumerate((("L", 16), ("C", 5), ("R", 14))):
        c.t(166, 50 + i * 9, l, "hot"); c.r(173, 51 + i * 9, 20, 4, "moss"); c.r(173, 51 + i * 9, v, 4, "cyan")
    plate(c, "PenaltyDuel", "orange"); return c

# ---------------------------------------------------------------- Thali
def thali(f, N=60):
    c = Cv(W, H, "deep")
    for x in range(0, W, 16):
        for y in range(0, 84, 16):
            if (x + y) // 16 % 2: c.r(x, y, 16, 16, mix(C["deep"], C["abyss"], .5))
    c.disc(100, 42, 40, "abyss"); c.disc(99, 40, 39, "grey"); c.disc(99, 40, 38, "steel"); c.disc(99, 40, 34, mix(C["steel"], C["grey"], .45))
    bowls = [(78, 25, "flame", "butter"), (99, 17, "grass", "turf"), (120, 25, "ember", "orange"), (127, 47, "hot", "butter")]
    for i, (x, y, a, b) in enumerate(bowls):
        c.disc(x, y, 10, "steel"); c.disc(x, y, 9, "hot"); c.disc(x, y, 8, "grey")
        r = min(7, max(-1, f - 4 - i * 7))
        if r >= 0:
            c.disc(x, y, r, a)
            if r == 7:
                for k in range(5): c.r(round(x + 4 * math.cos(k * 1.3 + i)), round(y + 4 * math.sin(k * 1.3 + i)), 2, 1, b)
    if f >= 33:
        r = min(13, 5 + (f - 33) * 3); c.disc(86, 55, r, h("D9A05B")); 
        if r == 13:
            c.ring(86, 55, 12, h("B97A3C"))
            for a, b in ((-5, -3), (4, 2), (-1, 6), (6, -5), (-7, 4), (1, -7)): c.r(86 + a, 55 + b, 3, 2, h("9A5A2C"))
    if f >= 40:
        for j in range(5): c.r(107 - j, 56 + j, 5 + 2 * j, 1, "hot")
        for k in range(4): c.px(106 + k * 2, 59 - k % 2, "butter")
    tags = [("dal", 11), ("palak", 18), ("sabzi", 25), ("dahi", 32), ("roti", 38)]
    for i, (t, at) in enumerate(tags):
        if f >= at: c.r(8, 9 + i * 13, 3, 5, "flame"); c.t(15, 9 + i * 13, t, "hot")
    done = sum(f >= at for _, at in tags); c.r(152, 10, 40, 6, "abyss"); c.r(153, 11, round(38 * done / 5), 4, "orange")
    for k, (col, n) in enumerate((("cyan", 5), ("pink", 7), ("flame", 9))):
        c.r(152, 24 + k * 10, 40, 4, "abyss"); c.r(152, 24 + k * 10, min(38, done * n), 4, col)
    plate(c, "Thali", "flame"); return c

# ---------------------------------------------------------------- Skyjo
def skyjo(f, N=60):
    c = Cv(W, H, "wine")
    for x in range(0, W, 10): c.r(x, 0, 4, 82, mix(C["wine"], C["maroon"], .55))
    c.r(0, 70, W, 14, "brick"); c.r(0, 70, W, 1, "ember")
    def col(n): return "rose" if n < 0 else "cyan" if n == 0 else "grass" if n < 5 else "flame" if n < 9 else "ember"
    def card(x, y, n, up=1.0, w=17, hh=21):
        ww = max(1, round(w * abs(math.cos(up * math.pi)))) if 0 < up < 1 else w; x += (w - ww) // 2
        face = up >= .5
        c.r(x + 1, y + 1, ww, hh, "ink"); c.r(x, y, ww, hh, "hot")
        if ww > 4:
            c.r(x + 1, y + 1, ww - 2, hh - 2, col(n) if face else "plum")
            if face and ww > 20: c.ct(x + ww / 2 + 1, y + 11, str(n), "ink", "mid")
            elif face and ww > 12: c.ct(x + ww / 2 + .5, y + 8, str(n), "ink")
            elif not face: c.box(x + 3, y + 3, ww - 6, hh - 6, "rose")
    grid = [[-2, 7, 3, 11], [0, 7, 5, 1], [4, 7, -1, 8]]
    order = [(0, 0), (1, 1), (2, 3), (0, 1), (1, 2), (2, 1)]
    for r in range(3):
        for k in range(4):
            x, y = 14 + k * 20, 3 + r * 24
            if k == 1 and f >= 40:
                y -= (f - 40) ** 2 // 2
                if y < -24: continue
            up = 0
            if (r, k) in order: up = min(1, max(0, (f - 3 - order.index((r, k)) * 5) / 4))
            if k == 1 and 32 <= f < 40 and f % 4 < 2: c.r(x - 2, y - 2, 21, 25, "butter")
            card(x, y, grid[r][k], up)
    for i in range(3): card(118 + i, 20 - i, 0, 0, 24, 32)
    card(152, 18, 7, 1, 24, 32)
    who = f // 15 % 4
    for i, cc in enumerate(("cyan", "flame", "pink", "grass")):
        c.r(116 + i * 17, 60 - (2 if i == who else 0), 9, 10, cc); c.r(118 + i * 17, 54 - (2 if i == who else 0), 5, 6, "skin")
    plate(c, "Skyjo", "pink", "wine"); return c

# ---------------------------------------------------------------- FitGrit
def fitgrit(f, N=48):
    c = Cv(W, H, "abyss")
    for x in range(0, W, 20): c.r(x, 0, 1, 82, "deep")
    for y in range(10, 82, 18): c.r(0, y, W, 1, "deep")
    c.r(0, 70, W, 14, "smoke"); c.r(30, 70, 120, 3, "rose")
    d = (1 - math.cos(f / 12 * math.tau)) / 2; n = f // 12 + (1 if f % 12 >= 10 else 0)
    foot = (140, 68); sh = (62, 40 + 18 * d); hip = (100, 50 + 11 * d); knee = (121, 59 + 5 * d); hand = (58, 68)
    el = (58 + 16 * d, (sh[1] + 68) / 2 - 2 * d); head = (50, sh[1] - 6)
    for a, b, w in ((sh, hip, 9), (hip, knee, 8), (knee, foot, 6), (sh, el, 5), (el, hand, 5)): c.line(a, b, "ember" if w > 6 else "skin", w)
    c.disc(round(head[0]), round(head[1]), 6, "skin"); c.r(round(head[0]) - 5, round(head[1]) - 7, 11, 4, "hair")
    for a, b in ((head, sh), (sh, hip), (hip, knee), (knee, foot), (sh, el), (el, hand)): c.line(a, b, "cyan", 1)
    for p in (head, sh, hip, knee, foot, el, hand): c.r(round(p[0]) - 1, round(p[1]) - 1, 3, 3, "flame")
    c.r(152, 8, 40, 32, "ink"); c.box(152, 8, 40, 32, "teal"); c.ct(172, 13, str(8 + n), "flame", "mid"); c.ct(172, 30, "reps", "hot")
    c.r(8, 8, 34, 5, "deep"); c.r(8, 8, round(34 * d), 5, "cyan" if d < .9 else "flame")
    plate(c, "FitGrit", "cyan", "deep"); return c

ALL = dict(shoulder=(shoulder, 60), switchboard=(switchboard, 60), penaltyduel=(penalty, 72), thali=(thali, 60), skyjo=(skyjo, 60), fitgrit=(fitgrit, 48))
# First frame shown to people who turn animation off
START = dict(shoulder=36, switchboard=50, penaltyduel=14, thali=50, skyjo=34, fitgrit=0)

if __name__ == "__main__":
    import sys
    if "sheet" in sys.argv:
        s = Image.new("RGB", (W * 3 + 8, (H + 4) * 6))
        for j, (k, (fn, n)) in enumerate(ALL.items()):
            for i, t in enumerate((.18, .55, .8)): s.paste(fn(int(n * t), n).im, (i * (W + 4), j * (H + 4)))
        s.resize((s.width * 2, s.height * 2), 0).save("/tmp/cards.png")
    else:
        for k, (fn, n) in ALL.items(): gif([fn((i + START[k]) % n, n) for i in range(n)], f"{k}.gif")
