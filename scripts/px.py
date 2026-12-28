"""Tiny pixel-art helpers shared by every drawing in this profile."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
SCALE = 4

def h(s): return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))

C = {k: h(v) for k, v in dict(
    ink="120A14", plum="1F1024", wine="35132C", maroon="5A1A2E", brick="8C2A2E",
    ember="C9432B", coral="E8623A", orange="FF8F2E", flame="FFC23C", butter="FFE58A",
    hot="FFF6DC", cyan="3DE8E0", teal="14808A", deep="0E3B48", abyss="0A1F2B",
    pink="FF3D7F", rose="A8265C", grass="2E8B57", turf="1F6B4A", moss="134433",
    skin="C98A5B", shade="8F5B3B", hair="1A0E12", grey="6B5A6E", steel="A99BAA", smoke="3A2A40",
).items()}

FONTS = {
    "big": ("jersey-25-latin-400.ttf", 41),
    "mid": ("jersey-10-latin-400.ttf", 18.667),
    "tiny": ("tiny5-latin-400.ttf", 8),
}
_f = {}
def font(n):
    if n not in _f:
        p, s = FONTS[n]; _f[n] = ImageFont.truetype(os.path.join(HERE, "fonts", p), s)
    return _f[n]

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))

class Cv:
    def __init__(s, w, hh, bg="ink"):
        s.w, s.h = w, hh
        s.im = Image.new("RGB", (w, hh), s.c(bg)); s._d()
    def _d(s):
        s.d = ImageDraw.Draw(s.im); s.d.fontmode = "1"; s.p = s.im.load()
    def c(s, x): return C[x] if isinstance(x, str) else x
    def copy(s):
        n = object.__new__(Cv); n.w, n.h = s.w, s.h; n.im = s.im.copy(); n._d(); return n
    def r(s, x, y, w, hh, c):
        if w > 0 and hh > 0: s.d.rectangle((x, y, x + w - 1, y + hh - 1), fill=s.c(c))
    def box(s, x, y, w, hh, c): s.d.rectangle((x, y, x + w - 1, y + hh - 1), outline=s.c(c))
    def px(s, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < s.w and 0 <= y < s.h: s.p[x, y] = s.c(c)
    def line(s, a, b, c, w=1): s.d.line((*map(round, a), *map(round, b)), fill=s.c(c), width=w)
    def disc(s, x, y, r, c):
        for j in range(-r, r + 1):
            k = int(math.sqrt(max(0, (r + .35) ** 2 - j * j))); s.r(x - k, y + j, 2 * k + 1, 1, c)
    def ring(s, x, y, r, c):
        n = max(12, int(r * 8))
        for i in range(n): s.px(round(x + r * math.cos(i / n * math.tau)), round(y + r * math.sin(i / n * math.tau)), c)
    def tw(s, t, f="tiny"): return round(s.d.textlength(t, font=font(f)))
    def t(s, x, y, t, c, f="tiny", shadow=None):
        """y is the top of the capitals."""
        b = font(f).getbbox("H")[1]
        if shadow: s.d.text((x + 1, y - b + 1), t, font=font(f), fill=s.c(shadow))
        s.d.text((x, y - b), t, font=font(f), fill=s.c(c))
    def ct(s, cx, y, t, c, f="tiny", **k): s.t(round(cx - s.tw(t, f) / 2), y, t, c, f, **k)
    def grad(s, x, y, w, hh, stops):
        """Vertical dithered gradient through palette colours."""
        n = len(stops) - 1
        for j in range(hh):
            v = j / max(1, hh - 1) * n; k = min(n - 1, int(v)); fr = v - k
            for i in range(w):
                s.px(x + i, y + j, stops[k + 1] if fr * 16 > BAYER[(y + j) % 4][(x + i) % 4] + .5 else stops[k])
    def spr(s, x, y, rows, key, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in key: s.px(x + i, y + j, key[ch])
    def neon(s, x, y, t, c, glow, f="mid"):
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)): s.t(x + dx, y + dy, t, glow, f)
        s.t(x, y, t, c, f)
    def tint(s, box, col, a):
        reg = s.im.crop(box); s.im.paste(Image.blend(reg, Image.new("RGB", reg.size, s.c(col)), a), box); s._d()

def still(cv, name, scale=SCALE):
    cv.im.resize((cv.w * scale, cv.h * scale), 0).quantize(128, dither=0).save(os.path.join(OUT, name))

def gif(frames, name, fps=10, scale=SCALE):
    """One shared palette for all frames, then only store what changed."""
    ims = [f.im for f in frames]; w, hh = ims[0].size
    pick = ims[::max(1, len(ims) // 12)]
    sheet = Image.new("RGB", (w, hh * len(pick)))
    for i, m in enumerate(pick): sheet.paste(m, (0, i * hh))
    pal = sheet.quantize(250, method=Image.Quantize.MEDIANCUT, dither=0)
    p = os.path.join(OUT, name)
    out = []; prev = None
    for m in ims:                      # pixels that did not change become transparent, which compresses far better
        q = m.quantize(palette=pal, dither=0); raw = q.tobytes()
        if prev is not None: q.putdata([255 if u == v else u for u, v in zip(raw, prev)])
        prev = raw; q = q.resize((w * scale, hh * scale), 0); q.info["transparency"] = 255; out.append(q)
    pd = pal.getpalette(); pd += [0] * (768 - len(pd))
    for q in out: q.putpalette(pd)
    out[0].save(p, save_all=True, append_images=out[1:], duration=round(1000 / fps), loop=0, optimize=False, disposal=1, transparency=255)
    print(name, len(ims), "frames", os.path.getsize(p) // 1024, "KB")
