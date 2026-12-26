#!/usr/bin/env python3
"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

Deterministic, pure-stdlib (no Pillow, no network, no model calls) renderer.
Writes one 1024x1024 PNG to /output/entry.png: a round robot vacuum locked
in a western-style high-noon standoff with one lone stubborn sock on a
living-room rug. No text anywhere in the image.

Seeded RNG, no timestamps, no I/O besides the output file: running it twice
produces byte-identical output.
"""
import os
import random
import struct
import sys
import zlib
from math import cos, pi, sin, sqrt

W = H = 1024
SEED = 20261226
OUT = "/output/entry.png"


# ---------------------------------------------------------------- canvas
class Canvas:
    """Three-plane (R/G/B) canvas. Alpha blends use cached bytes.translate
    tables, so large translucent fills run at C speed in pure stdlib."""

    def __init__(self, w, h, bg=(0, 0, 0)):
        self.w, self.h = w, h
        self.r = [bytearray([bg[0]]) * w for _ in range(h)]
        self.g = [bytearray([bg[1]]) * w for _ in range(h)]
        self.b = [bytearray([bg[2]]) * w for _ in range(h)]
        self._tables = {}

    def _table(self, v, a):
        key = (v, a)
        t = self._tables.get(key)
        if t is None:
            ia = 255 - a
            t = bytes((v * a + o * ia) // 255 for o in range(256))
            self._tables[key] = t
        return t

    def blend_px(self, x, y, r, g, b, a):
        """Blend one pixel with alpha a (0..255)."""
        if 0 <= x < self.w and 0 <= y < self.h:
            ia = 255 - a
            self.r[y][x] = (r * a + self.r[y][x] * ia) // 255
            self.g[y][x] = (g * a + self.g[y][x] * ia) // 255
            self.b[y][x] = (b * a + self.b[y][x] * ia) // 255

    def rect(self, x0, y0, x1, y1, color, a=255):
        x0 = max(0, x0); y0 = max(0, y0)
        x1 = min(self.w, x1); y1 = min(self.h, y1)
        if x1 <= x0 or y1 <= y0:
            return
        for y in range(y0, y1):
            self.hline(x0, x1, y, color, a)

    def hline(self, x0, x1, y, color, a=255):
        if y < 0 or y >= self.h:
            return
        x0 = max(0, x0); x1 = min(self.w, x1)
        if x1 <= x0:
            return
        n = x1 - x0
        if a == 255:
            self.r[y][x0:x1] = bytes([color[0]]) * n
            self.g[y][x0:x1] = bytes([color[1]]) * n
            self.b[y][x0:x1] = bytes([color[2]]) * n
        else:
            self.r[y][x0:x1] = self.r[y][x0:x1].translate(
                self._table(color[0], a))
            self.g[y][x0:x1] = self.g[y][x0:x1].translate(
                self._table(color[1], a))
            self.b[y][x0:x1] = self.b[y][x0:x1].translate(
                self._table(color[2], a))

    def ellipse(self, cx, cy, rx, ry, color, a=255):
        if rx <= 0 or ry <= 0:
            return
        for dy in range(-ry, ry + 1):
            y = cy + dy
            if y < 0 or y >= self.h:
                continue
            t = 1.0 - (dy * dy) / float(ry * ry)
            if t < 0:
                continue
            dx = int(rx * sqrt(t))
            self.hline(cx - dx, cx + dx + 1, y, color, a)

    def circle(self, cx, cy, r, color, a=255):
        self.ellipse(cx, cy, r, r, color, a)

    def poly(self, pts, color, a=255):
        """Scanline polygon fill."""
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0, y1 = max(0, min(ys)), min(self.h - 1, max(ys))
        n = len(pts)
        for y in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x0, yy0 = pts[i]
                x1, yy1 = pts[(i + 1) % n]
                if yy0 == yy1:
                    continue
                if (yy0 <= y < yy1) or (yy1 <= y < yy0):
                    xs.append(x0 + (y - yy0) * (x1 - x0) / (yy1 - yy0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.hline(int(xs[k]), int(xs[k + 1]) + 1, y, color, a)

    def vgrad(self, y0, y1, top, bot):
        for y in range(max(0, y0), min(self.h, y1)):
            t = (y - y0) / max(1, (y1 - y0))
            c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
            self.hline(0, self.w, y, c)

    def speckle(self, rng, x0, y0, x1, y1, n, colors, a=40, rmax=2):
        for _ in range(n):
            x = rng.randint(x0, x1)
            y = rng.randint(y0, y1)
            c = colors[rng.randrange(len(colors))]
            r = rng.randint(1, rmax)
            self.circle(x, y, r, c, a)


def lerp(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


# ---------------------------------------------------------------- scene
def draw_scene():
    rng = random.Random(SEED)
    cv = Canvas(W, H)

    # --- wall (warm plaster, upper band) ---
    cv.vgrad(0, 252, (232, 214, 178), (214, 190, 148))
    # faint wallpaper pinstripe
    for x in range(24, W, 48):
        cv.rect(x, 0, x + 2, 252, (198, 172, 128), a=70)
    # picture-frame hint top-right (empty frame, no picture inside)
    cv.rect(742, 36, 978, 196, (96, 70, 44))
    cv.rect(754, 48, 966, 184, (222, 200, 160))
    cv.rect(766, 60, 954, 172, (186, 158, 118))
    # skirting board
    cv.rect(0, 252, W, 282, (236, 226, 204))
    cv.rect(0, 278, W, 282, (150, 128, 92))
    # --- wooden floor strip ---
    cv.vgrad(282, 330, (168, 122, 76), (146, 104, 62))
    for x in range(0, W, 128):
        cv.rect(x, 282, x + 3, 330, (110, 76, 44), a=160)
    for y in (296, 312):
        cv.rect(0, y, W, y + 2, (120, 84, 50), a=120)

    # --- rug: fills the frame below y=330 ---
    cv.vgrad(330, H, (126, 42, 34), (112, 36, 30))
    # rug weave speckle (sparse, keeps PNG small)
    cv.speckle(rng, 0, 330, W - 1, H - 1, 2600,
               [(150, 60, 48), (104, 34, 28), (140, 52, 40)], a=50, rmax=2)
    # outer border bands
    cv.rect(28, 356, W - 28, 372, (46, 58, 92))
    cv.rect(28, 372, W - 28, 380, (217, 164, 65))
    cv.rect(28, 380, W - 28, 396, (232, 220, 192))
    cv.rect(28, 396, W - 28, 402, (217, 164, 65))
    cv.rect(28, 972, W - 28, 988, (217, 164, 65))
    cv.rect(28, 988, W - 28, 996, (232, 220, 192))
    # side borders
    cv.rect(28, 356, 44, 996, (46, 58, 92))
    cv.rect(980, 356, 996, 996, (46, 58, 92))
    cv.rect(44, 356, 52, 996, (217, 164, 65))
    cv.rect(972, 356, 980, 996, (217, 164, 65))
    # diamond motif grid on the rug field
    for gy in range(440, 940, 84):
        for gx in range(120, 920, 84):
            ox = gx + (42 if ((gy - 440) // 84) % 2 else 0)
            if ox > 920:
                continue
            cv.poly([(ox, gy - 16), (ox + 14, gy), (ox, gy + 16),
                     (ox - 14, gy)], (217, 164, 65), a=150)
            cv.circle(ox, gy, 4, (232, 220, 192), a=170)
    # central medallion (behind the duel, low contrast so rivals pop)
    cxm, cym = 512, 640
    cv.poly([(cxm, cym - 150), (cxm + 190, cym), (cxm, cym + 150),
             (cxm - 190, cym)], (46, 58, 92), a=110)
    cv.poly([(cxm, cym - 110), (cxm + 140, cym), (cxm, cym + 110),
             (cxm - 140, cym)], (217, 164, 65), a=90)
    cv.poly([(cxm, cym - 66), (cxm + 84, cym), (cxm, cym + 66),
             (cxm - 84, cym)], (232, 220, 192), a=80)
    # rug fringe at the bottom edge
    for x in range(36, W - 30, 14):
        cv.rect(x, 996, x + 6, H, (226, 210, 176))

    # --- furniture legs intruding at the top corners (density) ---
    # table leg left
    cv.poly([(60, 330), (108, 330), (96, 470), (72, 470)], (58, 40, 26))
    cv.poly([(60, 330), (72, 330), (70, 470), (60, 470)], (88, 62, 40))
    # chair leg right
    cv.poly([(930, 330), (972, 330), (962, 440), (942, 440)], (58, 40, 26))
    cv.poly([(930, 330), (942, 330), (940, 440), (930, 440)], (88, 62, 40))
    # a fallen cushion edge, bottom-left corner
    cv.poly([(0, 900), (150, 940), (120, 1024), (0, 1024)], (58, 84, 96), a=220)
    cv.poly([(0, 900), (150, 940), (140, 970), (0, 960)], (76, 106, 120), a=220)

    # --- long dramatic shadows (sun from upper-left, high noon) ---
    # vacuum shadow, cast down-right
    for i, (dx, dy, rx, ry, a) in enumerate(
            [(60, 46, 190, 34, 46), (78, 58, 210, 40, 34), (96, 70, 228, 46, 22)]):
        cv.ellipse(360 + dx, 800 + dy, rx, ry, (20, 8, 6), a)
    # sock shadow
    for dx, dy, rx, ry, a in [(70, 52, 90, 22, 46), (88, 64, 104, 26, 34),
                              (106, 76, 118, 30, 22)]:
        cv.ellipse(700 + dx, 800 + dy, rx, ry, (20, 8, 6), a)

    # --- sunbeam shaft from upper-left (warm, translucent) ---
    cv.poly([(0, 0), (430, 0), (1024, 1024), (700, 1024)], (255, 233, 176), a=26)
    cv.poly([(0, 0), (240, 0), (860, 1024), (560, 1024)], (255, 240, 200), a=30)
    # dust motes drifting in the beam
    for _ in range(150):
        t = rng.random()
        x = int(60 + t * 860 + rng.randint(-30, 30))
        y = int(40 + t * 900 + rng.randint(-30, 30))
        r = rng.randint(1, 3)
        cv.circle(x, y, r, (255, 244, 214), a=rng.randint(90, 170))

    # --- dust-puff gunsmoke between the rivals ---
    for (px, py, pr, pa) in [(520, 560, 46, 90), (556, 536, 36, 80),
                             (492, 540, 30, 80), (540, 592, 30, 70),
                             (578, 576, 24, 70), (506, 596, 22, 60),
                             (560, 610, 18, 60)]:
        cv.circle(px, py, pr, (238, 228, 208), a=pa)
        cv.circle(px - pr // 3, py - pr // 3, pr // 2, (250, 244, 228), a=pa)

    # --- robot vacuum (left duelist) ---
    vx, vy = 360, 660
    # body: glossy dark disc, 3/4 top view
    cv.ellipse(vx, vy, 158, 128, (16, 17, 20))
    cv.ellipse(vx, vy, 148, 118, (43, 46, 51))
    cv.ellipse(vx - 6, vy - 6, 132, 104, (52, 56, 62))
    # top lid ring
    cv.ellipse(vx - 6, vy - 8, 108, 84, (70, 75, 82))
    cv.ellipse(vx - 6, vy - 8, 96, 73, (58, 62, 69))
    # glossy highlight arc (upper-left)
    for i in range(14):
        ang = pi * (1.05 + 0.55 * i / 13)
        hx = int(vx - 6 + 88 * cos(ang))
        hy = int(vy - 8 + 66 * sin(ang))
        cv.circle(hx, hy, 7, (150, 158, 168), a=60 - i * 2)
    # centre button + lidar turret
    cv.circle(vx - 6, vy - 8, 26, (30, 32, 37))
    cv.circle(vx - 6, vy - 8, 18, (84, 90, 100))
    cv.circle(vx - 6, vy - 8, 9, (24, 26, 30))
    # sensor "eye" staring at the sock (right side)
    cv.circle(vx + 96, vy - 6, 20, (10, 10, 12))
    cv.circle(vx + 96, vy - 6, 13, (190, 40, 30))
    cv.circle(vx + 100, vy - 10, 5, (255, 255, 255), a=220)
    # front bumper (right edge, facing the sock)
    cv.ellipse(vx + 118, vy + 6, 34, 92, (24, 25, 29), a=230)
    cv.ellipse(vx + 128, vy + 6, 18, 78, (16, 17, 20), a=230)
    # side brush splayed like a gunslinger's drawn hand: 4 bristles,
    # thicker now, stopping just short of the sock (no overlap)
    bx, by = vx + 138, vy + 34
    for k, (ex, ey, bend) in enumerate(
            [(596, 622, -26), (606, 668, -6), (600, 714, 14), (580, 748, 30)]):
        mx = (bx + ex) // 2 + bend
        my = (by + ey) // 2
        # bristle as a thin triangle strip
        cv.poly([(bx, by - 4), (mx, my - 4), (ex, ey - 3), (ex, ey + 3),
                 (mx, my + 4), (bx, by + 4)], (201, 194, 178))
        cv.circle(ex, ey, 4, (140, 132, 114))
    # brush hub
    cv.circle(bx, by, 12, (30, 31, 35))
    cv.circle(bx, by, 6, (120, 124, 132))
    # little dust puffs kicked up by the brush
    for (px, py, pr) in [(600, 640, 12), (616, 668, 9), (596, 692, 8)]:
        cv.circle(px, py, pr, (238, 228, 208), a=90)

    # --- the stubborn sock (right duelist, standing its ground) ---
    sx, sy = 700, 610  # base centre
    # sock body: upright tube, slight defiant lean back, toe pointing left
    # leg tube
    cv.poly([(664, 470), (736, 470), (742, 640), (742, 700), (668, 700),
             (660, 640)], (239, 230, 208))
    # cuff with stripes (top)
    cv.poly([(664, 470), (736, 470), (738, 512), (662, 512)], (176, 58, 46))
    cv.poly([(663, 490), (737, 490), (737, 500), (663, 500)], (46, 58, 92))
    cv.poly([(663, 502), (737, 502), (737, 512), (663, 512)], (232, 220, 192))
    # shading on the tube (right side darker, left lit)
    cv.poly([(716, 512), (738, 512), (742, 700), (724, 700)], (203, 184, 148), a=160)
    cv.poly([(664, 512), (682, 512), (678, 700), (668, 700)], (250, 244, 228), a=170)
    # heel bulge (back, right side) — subtle, so the foot reads as a sock
    cv.ellipse(742, 656, 20, 26, (226, 214, 186))
    cv.ellipse(746, 656, 13, 20, (203, 184, 148))
    # foot: long and flat, toe pointing LEFT toward the vacuum, planted
    cv.poly([(660, 636), (742, 636), (742, 696), (706, 712), (630, 712),
             (592, 700), (600, 668), (624, 648)], (239, 230, 208))
    cv.poly([(592, 700), (630, 712), (706, 712), (742, 696), (742, 686),
             (706, 700), (632, 700), (600, 690)], (203, 184, 148), a=200)
    # toe cap stripe near the tip
    cv.poly([(592, 684), (616, 672), (628, 696), (604, 706)], (176, 58, 46))
    # a loose thread curling off the cuff, like a gunslinger's loose hair
    for i in range(10):
        t = i / 9
        tx = int(736 + t * 34 + 8 * sin(t * 3.0))
        ty = int(478 + t * 26)
        cv.circle(tx, ty, 3, (200, 60, 40))
    # sock's own little dust puff at its base (it shuffled in, dug in)
    for (px, py, pr) in [(648, 724, 14), (668, 730, 10), (632, 716, 8)]:
        cv.circle(px, py, pr, (238, 228, 208), a=90)

    # --- vignette: darken the corners so the duel pops ---
    # corner darkening via concentric frame bands (cheap vignette)
    for d in range(0, 90, 6):
        a = 4 + d // 6
        cv.rect(0, 0, W, d, (24, 12, 8), a=a)
        cv.rect(0, H - d, W, H, (24, 12, 8), a=a)
        cv.rect(0, 0, d, H, (24, 12, 8), a=a)
        cv.rect(W - d, 0, W, H, (24, 12, 8), a=a)

    return cv


# ---------------------------------------------------------------- png out
def write_png(cv, path):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)  # filter: none
        row = bytearray(3 * cv.w)
        row[0::3] = cv.r[y]
        row[1::3] = cv.g[y]
        row[2::3] = cv.b[y]
        raw += row
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        c += struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
        return c

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", comp) \
        + chunk(b"IEND", b"")
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)
    return len(png)


def main():
    cv = draw_scene()
    try:
        size = write_png(cv, OUT)
        path = OUT
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "entry.png")
        size = write_png(cv, path)
    print(f"wrote {path} {W}x{H} {size} bytes")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
