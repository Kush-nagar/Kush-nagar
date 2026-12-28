"""The player card and the tech badges."""
from px import *

def flames(c, x0, x1, base, f, N, amp, cols, seed=0):
    for i, col in enumerate(cols):
        for x in range(x0, x1):
            a = f / N * math.tau
            v = .5 + .28 * math.sin(x * .55 + a * 2 + i + seed) + .22 * math.sin(x * 1.3 - a * 3 + i * 2)
            n = round(amp * (1 - i * .27) * v)
            c.r(x, base - n, 1, n, col)

def card(f, N=32):
    c = Cv(136, 190, "ink"); c.box(0, 0, 136, 190, "ember"); c.box(2, 2, 132, 186, "maroon")
    c.r(6, 6, 124, 13, "ember"); c.t(10, 10, "PLAYER 4639", "hot"); 
    for i in range(3): c.r(112 + i * 5, 10, 3, 5, "flame" if i <= f // 8 % 4 else "brick")
    # portrait
    X, Y, w, hh = 8, 22, 120, 92
    c.grad(X, Y, w, hh, [C[k] for k in ("brick", "ember", "coral", "coral")])
    for y in range(Y, Y + hh, 4): c.r(X, y, w, 1, mix(C["ember"], C["brick"], .35))
    cx = X + 60; b = 1 if f % 16 < 8 else 0
    flames(c, X + 14, X + w - 14, Y + hh, f, N, 58, ("orange", "flame", "butter"))
    # body: jacket with a lit collar
    for j in range(30):
        k = min(44, 22 + j * 2); c.r(cx - k, Y + 62 + j + b, 2 * k, 1, "ink"); c.px(cx - k, Y + 62 + j + b, "flame"); c.px(cx + k - 1, Y + 62 + j + b, "flame")
    c.r(cx - 8, Y + 52 + b, 16, 14, "shade")
    c.d.polygon([(cx - 20, Y + 62 + b), (cx - 8, Y + 58 + b), (cx - 1, Y + 78 + b), (cx - 12, Y + 80 + b)], fill=C["plum"]); c.d.polygon([(cx + 19, Y + 62 + b), (cx + 7, Y + 58 + b), (cx, Y + 78 + b), (cx + 11, Y + 80 + b)], fill=C["plum"])
    c.line((cx - 20, Y + 62 + b), (cx - 12, Y + 80 + b), "cyan"); c.line((cx + 19, Y + 62 + b), (cx + 11, Y + 80 + b), "cyan")
    c.r(cx + 20, Y + 76 + b, 12, 7, "ember"); c.ct(cx + 26.5, Y + 77 + b, "KN", "hot")
    # head
    c.r(cx - 15, Y + 24 + b, 30, 26, "skin"); c.r(cx - 13, Y + 50 + b, 26, 4, "skin"); c.r(cx - 9, Y + 54 + b, 18, 2, "skin")
    c.r(cx - 15, Y + 24 + b, 6, 26, "shade"); c.r(cx - 13, Y + 50 + b, 6, 4, "shade"); c.r(cx - 18, Y + 34 + b, 3, 8, "shade"); c.r(cx + 15, Y + 34 + b, 3, 8, "skin")
    # hair, burning at the edges
    flames(c, cx - 19, cx + 19, Y + 22 + b, f, N, 20, ("orange", "flame", "butter"), 2)
    c.r(cx - 17, Y + 12 + b, 34, 13, "hair"); c.r(cx - 13, Y + 8 + b, 25, 5, "hair"); c.r(cx - 6, Y + 6 + b, 13, 3, "hair"); c.r(cx - 17, Y + 24 + b, 5, 9, "hair"); c.r(cx + 13, Y + 24 + b, 4, 7, "hair")
    for i in (-9, -2, 5, 10): c.r(cx + i, Y + 24 + b, 4, 3, "hair")
    for i in (-10, 0, 8): c.r(cx + i, Y + 11 + b, 5, 1, "smoke")
    # visor
    c.r(cx - 18, Y + 32 + b, 36, 9, "ink"); c.r(cx - 16, Y + 33 + b, 32, 7, "teal"); c.r(cx - 16, Y + 33 + b, 32, 2, "cyan")
    s = -16 + (f * 2) % 44
    for i in range(4):
        if -16 <= s + i < 16: c.r(cx + s + i, Y + 33 + b, 1, 7, "hot")
    c.r(cx - 1, Y + 44 + b, 3, 2, "shade"); c.r(cx - 5, Y + 49 + b, 11, 1, "maroon"); c.px(cx + 6, Y + 48 + b, "maroon")
    c.box(X - 1, Y - 1, w + 2, hh + 2, "flame")
    # sheet
    rows = [("Name", "Kushagra Nagar"), ("Base", "Katy, Texas"), ("Class", "of 2027"), ("Team", "FIRST 4639"), ("Quest", "2027 internship")]
    for i, (a, v) in enumerate(rows):
        y = 121 + i * 11; c.t(10, y, a, "orange"); c.t(42, y, v, "hot")
    if f % 16 < 10: c.r(42 + c.tw("2027 internship") + 3, 165, 3, 5, "cyan")
    c.r(8, 177, 120, 1, "maroon")
    for i in range(12): c.r(10 + i * 10, 180, 7, 4, ["ember", "coral", "orange", "flame"][i // 3])
    return c

I = dict(
    snake=["..####...", ".##..##..", ".##......", "..####...", "....###..", ".....##..", ".##.###..", "..####...", "........."],
    braces=["..##.##..", ".#.....#.", ".#.....#.", ".#.....#.", "#.......#", ".#.....#.", ".#.....#.", ".#.....#.", "..##.##.."],
    zap=[".....##..", "....##...", "...##....", "..#####..", "....##...", "...##....", "..##.....", ".##......", "........."],
    cup=["..#..#...", "...#..#..", ".........", "########.", "#######.#", "#######.#", "########.", ".######..", "########."],
    dart=["......###", ".....####", "....####.", "...####..", "..####...", ".####....", "###......", "##.......", "........."],
    db=[".#######.", "#########", ".#######.", ".........", "#########", ".#######.", ".........", "#########", ".#######."],
    brain=["..##.##..", ".###.###.", "####.####", "###..####", "####.####", "####..###", "####.####", ".###.###.", "..##.##.."],
    tree=["....#....", "...###...", "..##.##..", ".##...##.", ".#.....#.", ".#..#..#.", "##.##.##.", "#..#.#..#", "........."],
    bars=["......##.", "......##.", "...##.##.", "...##.##.", "...##.##.", "##.##.##.", "##.##.##.", "##.##.##.", "########."],
    eye=[".........", "..#####..", ".##...##.", "##..#..##", "#..###..#", "##..#..##", ".##...##.", "..#####..", "........."],
    box=["###...###", "#.......#", "#..###..#", "..#...#..", "..#...#..", "..#...#..", "#..###..#", "#.......#", "###...###"],
    atom=["..#...#..", ".#.###.#.", ".##...##.", ".#.###.#.", "#..###..#", ".#.###.#.", ".##...##.", ".#.###.#.", "..#...#.."],
    tri=["....#....", "....#....", "...###...", "...#.#...", "..##.##..", "..#...#..", ".##...##.", ".#######.", "........."],
    speed=["........#", "......##.", "....###..", "..#####..", "....###..", "..###....", ".##......", "#........", "........."],
    hexa=["...###...", ".##...##.", "#.......#", "#..#.#..#", "#..##...#", "#..#.#..#", "#.......#", ".##...##.", "...###..."],
    phone=[".#######.", ".#.....#.", ".#.....#.", ".#.....#.", ".#.....#.", ".#.....#.", ".#.....#.", ".###.###.", ".#######."],
    branch=[".##...##.", ".##...##.", "..#...#..", "..#..##..", "..###....", "..#......", "..#......", ".##......", ".##......"],
)
ROWS = [("Languages", [("Python", "snake", "flame"), ("TypeScript", "braces", "cyan"), ("JavaScript", "zap", "butter"), ("Java", "cup", "coral"), ("Dart", "dart", "cyan")]),
        ("Machine learning", [("PyTorch", "brain", "coral"), ("scikit-learn", "tree", "orange"), ("LightGBM", "bars", "flame"), ("OpenCV", "eye", "pink"), ("YOLO", "box", "cyan")]),
        ("Apps and backends", [("React", "atom", "cyan"), ("Next.js", "tri", "hot"), ("FastAPI", "speed", "flame"), ("Node.js", "hexa", "coral"), ("Flutter", "phone", "cyan")]),
        ("Data and tools", [("PostgreSQL", "db", "steel"), ("SQLite", "db", "cyan"), ("Supabase", "zap", "orange"), ("Firebase", "zap", "flame"), ("Git", "branch", "pink")])]
DARK = dict(flame="brick", cyan="deep", butter="brick", coral="maroon", steel="smoke", orange="maroon", pink="wine", hot="smoke")

def loadout():
    c = Cv(420, 172, "ink"); c.box(0, 0, 420, 172, "maroon"); y = 9
    for title, items in ROWS:
        c.t(10, y, title, "steel"); y += 9; x = 10
        for t, ic, col in items:
            w = c.tw(t, "mid") + 21
            if x + w > 412: x = 10; y += 22
            c.r(x, y, w, 18, col); c.r(x, y + 16, w, 2, DARK[col]); c.r(x, y, 17, 18, DARK[col]); c.r(x, y, w, 1, "hot")
            c.spr(x + 4, y + 5, I[ic], {"#": C["hot"]}); c.t(x + 20, y + 4, t, "ink", "mid"); x += w + 3
        y += 25
    print("loadout used height", y); c.im = c.im.crop((0, 0, 420, min(172, y + 2))); c.h = c.im.height; c._d(); c.box(0, 0, 420, c.h, "maroon"); still(c, "loadout.png")

if __name__ == "__main__":
    gif([card(i) for i in range(32)], "card.gif", fps=9); loadout()
