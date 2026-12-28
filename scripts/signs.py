"""Section signs, contact buttons and the footer strip."""
from px import *
import hero

def sign(name, text, col="flame", glow="brick"):
    c = Cv(20, 20); w = c.tw(text, "mid") + 20
    c = Cv(w, 24, "ink"); c.box(0, 0, w, 24, "maroon")
    for i in range(3, w - 2, 6): c.px(i, 2, col); c.px(i, 21, col)
    c.neon(10, 6, text, "hot", glow); still(c, f"sign-{name}.png")

ICONS = dict(
    mail=["###########", "#.#.....#.#", "#..#...#..#", "#...#.#...#", "#....#....#", "#.........#", "#.........#", "###########"],
    person=["...#####...", "...#####...", "...#####...", "....###....", "..#######..", ".#########.", ".#########.", ".#########."],
    play=["...#.......", "...###.....", "...#####...", "...#######.", "...#######.", "...#####...", "...###.....", "...#......."])

def button(name, text, icon, col, under):
    c = Cv(10, 10); w = c.tw(text, "mid") + 34
    c = Cv(w, 25, "ink"); c.r(0, 0, w, 22, col); c.r(0, 22, w, 3, under); c.r(0, 0, w, 1, "hot")
    c.spr(8, 7, ICONS[icon], {"#": C["ink"]}); c.t(25, 5, text, "ink", "mid"); still(c, f"btn-{name}.png")

def footer(f, N=80):
    W, H = 420, 50; c = Cv(W, H, "plum")
    c.grad(0, 0, W, 36, [C[k] for k in ("plum", "wine", "maroon", "brick", "ember")])
    rnd = random.Random(3); x = 0
    while x < W:
        w = rnd.randrange(10, 26); y = rnd.randrange(8, 29); c.r(x, y, w, 36 - y, "wine")
        for i in range(x + 3, x + w - 3, 4):
            for j in range(y + 3, 34, 5):
                if rnd.random() < .3: c.r(i, j, 2, 2, rnd.choice(["orange", "flame", "maroon"]))
        x += w + rnd.randrange(0, 3)
    c.r(0, 36, W, 14, "ink"); c.r(0, 36, W, 1, "coral")
    x = -40 + (W + 80) * f / N; hero.robot(c, x, 24, f, 1); hero.ball(c, x + 28 + 2 * math.sin(f / 5 * math.tau), 33, f)
    c.r(0, 37, W, 13, "ink")
    for i in range(0, W, 14): c.r(i, 42, 7, 2, "maroon")
    return c

if __name__ == "__main__":
    sign("projects", "Projects"); sign("research", "Research", "cyan", "deep"); sign("tools", "Loadout", "pink", "wine"); sign("stats", "Live stats", "orange", "brick")
    button("email", "Email me", "mail", "flame", "ember"); button("linkedin", "LinkedIn", "person", "cyan", "teal"); button("shoulder", "Try Shoulder", "play", "orange", "brick")
    gif([footer((i + 30) % 80) for i in range(80)], "footer.gif")
