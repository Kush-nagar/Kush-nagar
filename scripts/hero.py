"""The banner: a flooded pixel Houston where every sign is a real project."""
from px import *

W, H, N, WL = 420, 184, 60, 152   # width, height, frames, water line
random.seed(4639)

def tower(c, x, y, w, base, body, edge, lit, dens=.35, step=(4, 5), win=(2, 2)):
    c.r(x, y, w, base - y, body); c.r(x, y, 1, base - y, edge); c.r(x, y, w, 1, edge)
    for j in range(y + 4, base - 3, step[1]):
        for i in range(x + 3, x + w - 3, step[0]):
            if random.random() < dens: c.r(i, j, *win, random.choice(lit))

def static():
    c = Cv(W, H)
    c.grad(0, 0, W, WL, [C[k] for k in ("ink", "plum", "wine", "maroon", "brick", "ember", "coral", "orange")])
    for _ in range(34): c.px(random.randrange(W), random.randrange(40), random.choice(["maroon", "brick", "grey"]))
    c.disc(56, 88, 41, "coral"); c.disc(56, 88, 37, "orange"); c.disc(56, 88, 33, "flame"); c.disc(56, 89, 27, "butter")
    # far skyline
    far, x = C["ember"], 0
    while x < W:
        w = random.randrange(9, 22); y = random.randrange(84, 118) if x > 104 else random.randrange(106, 119)
        c.r(x, y, w, WL - y, mix(C["brick"], C["ember"], .45))
        if random.random() < .35: c.r(x + w // 2, y - 7, 1, 7, mix(C["brick"], C["ember"], .45))
        x += w + random.randrange(0, 3)
    # middle skyline
    x = -4
    while x < W:
        w = random.randrange(16, 30); y = random.randrange(74, 112) if x > 90 else 116
        if x + w < 100 and x > 8: x += w; continue
        if x <= 8: y = 88
        tower(c, x, y, w, WL, C["maroon"], C["ember"], ["orange", "flame", "brick"], .28)
        if random.random() < .5: c.r(x + 4, y - 3, 6, 3, "maroon"); c.r(x + 6, y - 10, 1, 8, "maroon")
        x += w + random.randrange(2, 7)
    # near buildings
    tower(c, 116, 80, 262, WL, C["plum"], C["brick"], ["maroon", "wine"], .5)
    tower(c, 372, 62, 48, WL, C["wine"], C["coral"], ["orange", "flame", "maroon", "cyan"], .4)
    c.r(384, 56, 14, 6, "wine"); c.r(390, 38, 1, 18, "wine")
    # rooftop for the player and the robot
    c.r(0, 122, 112, WL - 122, "ink"); c.r(0, 122, 112, 1, "coral"); c.r(0, 123, 112, 2, "maroon")
    for i in range(4, 108, 8):
        if random.random() < .45: c.r(i, 130, 4, 3, random.choice(["flame", "maroon", "orange"]))
        if random.random() < .45: c.r(i, 140, 4, 3, random.choice(["flame", "maroon", "maroon"]))
    # name sign on its scaffolding
    for i in range(122, 384, 14):
        c.line((i, 73), (i + 7, 80), "ink"); c.line((i + 7, 80), (i + 14, 73), "ink")
    c.r(116, 72, 270, 1, "ink"); c.r(116, 79, 262, 1, "ink")
    c.r(104, 31, 296, 42, "ink"); c.box(104, 31, 296, 42, "maroon")
    for i in range(108, 398, 9): c.px(i, 33, "flame"); c.px(i, 70, "flame")
    return c

BASE = static()

KEY = dict(H=C["hair"], S=C["skin"], s=C["shade"], C=C["cyan"], c=C["teal"], K=C["hot"], k=C["steel"], B=C["orange"], O=C["flame"])
STAND = ["....HHHH....", "...HHHHHH...", "...HHHSSS...", "...HHSSSS...", "....SSSS....", ".....SS.....", "..CCCCCCC...",
         ".CCCCCCCCC..", ".CCCCCCCCCC.", ".CC.CCCC.SS.", ".SS.CCCC.SS.", ".SS.cCCC....", "..S.cccc....", "....KKKKK...",
         "....KKKKK...", "....KK.KK...", "....SS.SS...", "....SS.SS...", "....KK.KK...", "....KK.KK...", "....BB.BBB..", "....BBBBBB.."]
KICK = STAND[:13] + ["....KKKKKK..", "....KKKKKKK.", "....KK..KKSS", "....SS...SSS", "....SS....KK", "....KK....KK", "....KK...BBB",
                     "....BB......", "....BBB....."]

def ball(c, x, y, f=0):
    x, y = round(x), round(y)
    c.r(x - 1, y - 2, 3, 5, "hot"); c.r(x - 2, y - 1, 5, 3, "hot")
    c.px(x + (f // 2 % 3) - 1, y, "ink"); c.px(x - (f // 2 % 3) + 1, y + 1, "ink")

def player(c, x, y, f):
    k = f % 12; kick = k in (0, 1, 11)
    c.spr(x, y, KICK if kick else STAND, KEY)
    u = k / 12; ball(c, x + 14, y + 17 - 88 * u * (1 - u), f)

def robot(c, x, y, f, look=0):
    x = round(x)
    c.r(x + 9, y - 13, 3, 14, "steel"); c.r(x + 9, y - 13, 1, 14, "hot")
    c.r(x + 5, y - 19, 14, 8, "smoke"); c.box(x + 5, y - 19, 14, 8, "steel")
    if f % 30 not in (14, 15):
        c.r(x + 9 + look, y - 17, 3, 4, "cyan"); c.r(x + 14 + look, y - 17, 3, 4, "cyan")
    else: c.r(x + 9 + look, y - 15, 3, 1, "teal"); c.r(x + 14 + look, y - 15, 3, 1, "teal")
    c.r(x + 2, y, 20, 2, "steel")
    c.r(x, y + 2, 24, 7, "ember"); c.r(x, y + 2, 24, 1, "coral"); c.ct(x + 12, y + 3, "4639", "hot")
    for w in (3, 10, 17): c.r(x + w, y + 9, 4, 3, "smoke"); c.px(x + w + 1 + (round(x) + w) % 2, y + 10, "steel")

def shop(c, x, y, w, hh, cut):
    """One scene, two moods. Only light and colour change, like in the real app."""
    warm = ("orange", "flame", "butter", "brick", "maroon", "ember"); cold = ("deep", "teal", "cyan", "abyss", "ink", "deep")
    for side, (sky, glow, lamp, wall, dark, road) in ((0, warm), (1, cold)):
        a, b = (0, cut) if side == 0 else (cut, w)
        def R(i, j, ww, hh_, col):
            l, r = max(a, i), min(b, i + ww)
            c.r(x + l, y + j, r - l, hh_, col)
        R(0, 0, w, hh, sky); R(0, hh - 6, w, 6, road)
        R(8, 7, w - 16, hh - 13, wall); R(8, 7, w - 16, 3, dark)
        for i in range(10, w - 10, 6): R(i, 10, 3, 3, lamp)
        R(13, 16, 12, 8, glow); R(29, 16, 7, hh - 22, dark); R(40, 16, w - 53, 8, glow); R(30, 17, 5, 4, lamp)
        R(4, 9, 1, hh - 15, dark); R(3, 8, 3, 2, lamp)

def penalty(c, x, y, w, hh, f):
    k, u = divmod(f, 20); zones = [(0, 1, -1), (2, 0, 1), (1, 0, -1)][k % 3]
    c.r(x, y, w, hh, "moss"); c.r(x, y + hh - 8, w, 8, "turf")
    gx, gy, gw, gh = x + 6, y + 4, w - 12, hh - 13; heat = [["wine", "rose", "ember"], ["ember", "maroon", "orange"]]
    zw = gw // 3
    for j in (0, 1):
        for i in (0, 1, 2): c.r(gx + i * zw, gy + j * gh // 2, zw - 1, gh // 2 - 1, heat[j][i])
    c.box(gx - 1, gy - 1, zw * 3 + 1, gh + 2, "hot"); c.r(gx, gy + gh, zw * 3 - 1, 1, "turf")
    s = min(1, max(0, (u - 6) / 5)); cx = gx + zw * 1.5
    tx, ty = gx + zw * (zones[0] + .5), gy + gh * (.25 + .5 * zones[1])
    kx = cx + zones[2] * s * zw * .8
    if s < .4: c.r(round(kx) - 1, gy + gh - 9, 3, 9, "flame"); c.r(round(kx) - 1, gy + gh - 11, 3, 2, "skin")
    else: c.r(round(kx) - 5, gy + gh - 6, 9, 3, "flame"); c.r(round(kx) + (4 if zones[2] > 0 else -7), gy + gh - 7, 3, 3, "skin")
    ball(c, cx + (tx - cx) * s, y + hh - 4 + (ty - y - hh + 4) * s, f if s < 1 else 0)

def film(c, x, y, w, hh, f):
    """Match film from above. The brackets are the moment a coach picked."""
    c.r(x, y, w, hh, "turf")
    for i in range(0, w, 12): c.r(x + i, y, 6, hh - 6, mix(C["turf"], C["moss"], .5))
    c.box(x + 2, y + 2, w - 4, hh - 10, "grass"); c.r(x + w // 2, y + 2, 1, hh - 10, "grass"); c.ring(x + w // 2, y + 14, 6, "grass")
    pts = [(12, 8, 1), (20, 19, 2), (30, 10, 3), (39, 20, 4), (47, 7, 5), (55, 16, 6), (16, 14, 7), (43, 13, 8)]
    for i, (a, b, k) in enumerate(pts):
        X = x + a + round(3 * math.sin(f / N * math.tau * (1 + k % 2) + k)); Y = y + b + round(2 * math.cos(f / N * math.tau + k * 2))
        c.r(X, Y, 2, 2, "cyan" if i % 2 else "flame")
        if i == 3:
            for sx in (-1, 1):
                ex = X - 4 if sx < 0 else X + 5
                c.r(ex, Y - 4, 1, 10, "hot"); c.r(ex if sx < 0 else ex - 2, Y - 4, 3, 1, "hot"); c.r(ex if sx < 0 else ex - 2, Y + 5, 3, 1, "hot")
    c.r(x, y + hh - 6, w, 6, "ink"); c.r(x + 3, y + hh - 4, w - 6, 2, "smoke"); c.r(x + 3, y + hh - 4, round((w - 6) * f / N), 2, "orange")
    for m in (18, 37, 52): c.r(x + m, y + hh - 5, 1, 4, "cyan")

def debris(c, f):
    """Unlabelled debris on the left of the orbit, grouped into clusters on the right."""
    rnd = random.Random(7); cols = ["cyan", "flame", "pink"]
    for g in range(3):
        a0 = [.6, .74, .88][g]
        for i in range(14):
            a = (a0 + rnd.uniform(-.045, .045) + .012 * math.sin((f / N + i / 14) * math.tau)) * math.pi
            r = 1 + rnd.uniform(-.09, .09)
            px_, py = 210 - 215 * r * math.cos(math.pi - a) , 118 - 108 * r * math.sin(a)
            c.px(px_, py, cols[g]);
            if i % 4 == 0: c.px(px_ + 1, py, cols[g])
    # satellite
    x = 26 + 60 * f / N; y = 26 - 12 * math.sin(f / N * math.pi)
    a = 1 if 5 < f < 55 else 0
    if a:
        x, y = round(x), round(y)
        c.r(x, y, 4, 3, "hot"); c.r(x - 6, y, 5, 3, "teal"); c.r(x + 5, y, 5, 3, "teal"); c.px(x + 1, y - 1, "steel")
        if f % 10 < 5: c.px(x + 2, y + 3, "pink")

def car(c, x, y):
    x = round(x)
    c.r(x, y, 18, 3, "smoke"); c.r(x + 4, y - 2, 8, 2, "teal"); c.r(x + 17, y + 1, 2, 1, "butter"); c.r(x - 1, y + 1, 1, 1, "pink")
    c.r(x + 3, y + 3, 3, 1, "cyan"); c.r(x + 12, y + 3, 3, 1, "cyan")

def frame(f):
    c = BASE.copy(); debris(c, f)
    car(c, -30 + (W + 60) * ((f / N) % 1), 78)
    c2 = BASE  # near layer sits in front of the car
    c.im.paste(c2.im.crop((104, 31, 400, 80)), (104, 31)); c.im.paste(c2.im.crop((116, 80, 420, WL)), (116, 80)); c.im.paste(c2.im.crop((400, 62, 420, 80)), (400, 62)); c._d()
    # name
    lit = f not in (31, 33)
    w = c.tw("KUSHAGRA NAGAR", "big")
    x = 104 + (296 - w) // 2
    if lit:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (2, 0), (-2, 0), (0, 2), (0, -2)): c.t(x + dx, 38 + dy, "KUSHAGRA NAGAR", "maroon", "big")
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)): c.t(x + dx, 38 + dy, "KUSHAGRA NAGAR", "ember", "big")
    c.t(x, 38, "KUSHAGRA NAGAR", "hot" if lit else "butter", "big")
    # billboards, one per project
    c.r(122, 87, 70, 40, "ink"); film(c, 124, 89, 66, 36, f); c.ct(157, 130, "Shoulder", "butter")
    c.r(196, 87, 60, 40, "ink"); cut = round(28 + 24 * math.sin(f / N * math.tau)); shop(c, 198, 89, 56, 36, cut)
    c.r(198 + cut, 88, 1, 38, "hot"); c.ct(226, 130, "Switchboard", "butter")
    c.r(260, 87, 64, 40, "ink"); penalty(c, 262, 89, 60, 36, f); c.ct(292, 130, "PenaltyDuel", "butter")
    c.r(328, 87, 43, 36, "ink"); c.ct(349.5, 115, "Skyjo", "butter")
    for i, (n, col) in enumerate((("-2", "cyan"), ("7", "flame"), ("12", "pink"))):
        up = 2 if (f // 5) % 12 == i * 4 else 0
        c.r(330 + i * 13, 93 - up, 12, 18, "hot"); c.r(331 + i * 13, 94 - up, 10, 16, col); c.ct(336.5 + i * 13, 99 - up, n, "ink")
    # food stall
    c.r(326, 126, 44, WL - 126, "ink"); c.r(328, 132, 40, 10, "orange"); c.r(328, 142, 40, 3, "brick")
    for i in range(326, 370, 8): c.r(i, 124, 4, 5, "ember"); c.r(i + 4, 124, 4, 5, "hot")
    c.r(340, 139, 12, 3, "steel"); c.r(337, 138, 18, 1, "hot")
    c.r(334, 146, 26, 6, "ink"); c.ct(348, 146, "Thali", "butter")
    for i in range(3): c.px(343 + i * 3 + (f // 4 + i) % 2, 136 - (f // 4 + i * 2) % 5, "hot")
    # lab hologram
    p = (f // 10) % 2; c.ring(400, 92, 15 + p, "rose")
    for i in range(14):
        a = i * 2.4; r = 3 + (i * 5) % 10; c.disc(round(400 + r * math.cos(a)), round(92 + r * math.sin(a)), 2, "pink" if (i + f // 10) % 4 else "butter")
    # rooftop crew
    player(c, 26, 100, f); robot(c, 72 + 5 * math.sin(f / N * math.tau), 110, f, look=round(math.sin(f / N * math.tau)))
    # flood water: mirror the city and ripple it
    src = c.im.load(); out = c.p
    for y in range(WL, H):
        d = y - WL; sy = max(0, WL - 1 - round(d * 2.1)); sh = round((1 + d / 9) * math.sin(d * .9 + f // 3 * 3 / N * math.tau * 3))
        k = min(.72, .22 + d * .017)
        row = [src[min(W - 1, max(0, i + sh)), sy] for i in range(W)]
        for i in range(W): out[i, y] = mix(row[i], C["abyss"], k)
    for i in range(16):
        yy = WL + 2 + (i * 7) % 29; xx = (i * 61 + round(8 * math.sin(f / N * math.tau + i))) % W; c.r(xx, yy, 5 + i % 5, 1, mix(C["orange"], C["abyss"], .35))
    c.r(0, WL, W, 1, mix(C["coral"], C["ink"], .3))
    # flood gauge
    c.r(114, 134, 5, 32, "hot")
    for j in range(0, 32, 4): c.r(114, 134 + j, 3 if j % 8 else 5, 1, "ember")
    return c

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        for f in map(int, sys.argv[1:]): frame(f).im.resize((W * 4, H * 4), 0).save(f"/tmp/hero{f}.png")
    else: gif([frame(f) for f in range(N)], "city.gif")
