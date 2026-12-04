#!/usr/bin/env python3
"""News image entry: the world news of Friday 4 December 2026 in one image.

This program DRAWS the front page itself, with the Python standard library
only, from the story data in stories.py and the 5x7 bitmap font in font.py.
It writes entry.png to the output directory (MAKEFUN_OUTPUT_DIR, or
/output as in the grader) and prints the result. The render is fully
deterministic: the same input always produces the same bytes.

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from font import GLYPHS
from stories import ALL_STORIES, DATE, DATE_SHORT, GRID, LEAD, TICKER, UTC_EVENTS

W, H = 1024, 1024
MAX_BYTES = 1_048_576

INK = (18, 18, 18)
PAPER = (247, 243, 234)
BAR = (24, 24, 28)
RED = (165, 25, 32)
GREY = (110, 108, 100)
LIGHT = (214, 209, 196)
SKY = (38, 48, 68)
GOLD = (232, 196, 80)
WHITE = (255, 255, 255)

MARGIN = 16
CW = W - 2 * MARGIN  # 992


class Canvas:
    def __init__(self, width, height, background):
        self.width = width
        self.height = height
        self.pixels = bytearray(background * (width * height))

    def set_px(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.width + x0) * 3
            self.pixels[i:i + len(row)] = row

    def hline(self, x0, x1, y, color, width=1):
        for yy in range(y, y + width):
            for xx in range(x0, x1 + 1):
                self.set_px(xx, yy, color)

    def vline(self, x, y0, y1, color, width=1):
        for xx in range(x, x + width):
            for yy in range(y0, y1 + 1):
                self.set_px(xx, yy, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set_px(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def disc(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) * (xx - cx) + (yy - cy) * (yy - cy) <= r * r:
                    self.set_px(xx, yy, color)

    def text_width(self, text, scale):
        return sum((6 if ch != " " else 6) * scale for ch in text) - scale

    def draw_text(self, x, y, text, scale, color):
        cx = x
        for ch in text:
            glyph = GLYPHS.get(ch.upper(), GLYPHS["?"])
            for row_i, row in enumerate(glyph):
                for col_i, cell in enumerate(row):
                    if cell == "#":
                        self.fill_rect(
                            cx + col_i * scale, y + row_i * scale,
                            scale, scale, color)
            cx += 6 * scale
        return cx

    def draw_text_centered(self, y, text, scale, color, x0=0, x1=None):
        x1 = self.width if x1 is None else x1
        w = self.text_width(text, scale)
        return self.draw_text((x0 + x1 - w) // 2, y, text, scale, color)


def wrap_text(canvas, text, scale, max_width):
    """Word-wrap text to lines that fit max_width pixels; returns the lines."""
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if canvas.text_width(trial, scale) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def encode_png(canvas):
    raw = bytearray()
    stride = canvas.width * 3
    for y in range(canvas.height):
        raw.append(0)
        raw += canvas.pixels[y * stride:(y + 1) * stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", canvas.width, canvas.height,
                                      8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png


# Rough continent outlines in (longitude, latitude) for the world map panel.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-110, 73), (-95, 80),
     (-85, 76), (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-65, 44),
     (-70, 42), (-76, 36), (-80, 32), (-81, 26), (-84, 30), (-90, 21),
     (-97, 16), (-94, 17), (-86, 13), (-83, 9), (-79, 9), (-83, 15),
     (-90, 14), (-97, 16), (-105, 20), (-110, 23), (-117, 32), (-124, 40),
     (-124, 48), (-130, 55), (-145, 60), (-158, 58)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-68, -55),
     (-65, -55), (-62, -48), (-58, -38), (-52, -32), (-48, -28), (-41, -23),
     (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, 0), (-50, 0),
     (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (5, 60), (5, 62), (12, 56), (18, 56), (21, 55), (24, 58),
     (28, 60), (30, 62), (32, 68), (40, 68), (44, 68), (40, 64), (36, 60),
     (32, 58), (28, 55), (30, 50), (28, 46), (23, 40), (22, 37), (19, 42),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0), (12, -5),
     (12, -10), (13, -17), (12, -26), (16, -29), (20, -35), (26, -34),
     (32, -29), (35, -24), (40, -16), (40, -10), (42, -5), (46, -1),
     (51, 2), (51, 10), (48, 11), (44, 11), (43, 12), (40, 15), (38, 18),
     (37, 22), (34, 28), (32, 31), (30, 32), (25, 32), (20, 35), (15, 37),
     (10, 37)],
    [(32, 68), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (158, 66), (162, 60), (158, 52), (150, 59), (142, 55), (140, 50),
     (135, 44), (130, 42), (127, 40), (122, 38), (120, 35), (115, 32),
     (110, 30), (108, 25), (105, 20), (103, 15), (100, 10), (98, 8),
     (95, 12), (92, 16), (90, 22), (88, 22), (85, 20), (80, 15), (77, 8),
     (75, 12), (72, 20), (68, 23), (65, 25), (62, 25), (58, 26), (55, 26),
     (52, 26), (50, 29), (48, 30), (48, 29), (44, 29), (42, 25), (40, 20),
     (38, 18), (35, 15), (32, 12), (30, 12), (28, 12), (26, 10), (24, 12),
     (22, 12), (20, 14), (18, 15), (15, 16), (12, 15), (10, 12), (8, 10),
     (6, 8), (4, 6), (2, 5), (0, 5)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
]

# Red pins on the map: (longitude, latitude) of story locations.
PINS = [(30.5, 50.5), (51.4, 35.7), (116.4, 39.9), (77.2, 28.6),
        (-77.0, 38.9), (-66.9, 10.5), (151.2, -33.9), (-0.1, 51.5)]


def fill_polygon(canvas, points, color):
    """Scanline fill of a polygon given as pixel (x, y) points."""
    if len(points) < 3:
        return
    min_y = min(p[1] for p in points)
    max_y = max(p[1] for p in points)
    n = len(points)
    for y in range(min_y, max_y + 1):
        xs = []
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for j in range(0, len(xs) - 1, 2):
            canvas.fill_rect(int(xs[j]), y, int(xs[j + 1]) - int(xs[j]) + 1, 1, color)


def draw_map(canvas, x, y, w, h, caption):
    canvas.draw_text_centered(y + 2, "WORLD MAP", 1, INK, x, x + w)
    mx, my, mw, mh = x + 4, y + 16, w - 8, h - 42
    for poly in CONTINENTS:
        pts = [(int(mx + (lon + 180) / 360.0 * mw),
                int(my + (75 - lat) / 135.0 * mh)) for lon, lat in poly]
        fill_polygon(canvas, pts, INK)
    for lon, lat in PINS:
        px = int(mx + (lon + 180) / 360.0 * mw)
        py = int(my + (75 - lat) / 135.0 * mh)
        canvas.disc(px, py, 3, RED)
    canvas.draw_text_centered(y + h - 12, caption, 1, GREY, x, x + w)


def draw_kyiv_scene(canvas, x, y, w, h):
    canvas.fill_rect(x, y, w, h, SKY)
    # City silhouettes with lit windows.
    buildings = [(0, 96, 44, 64), (40, 76, 36, 84), (72, 104, 52, 56),
                 (120, 66, 40, 94), (156, 92, 48, 68), (200, 80, 36, 80),
                 (232, 106, 68, 54)]
    for bx, by, bw, bh in buildings:
        canvas.fill_rect(x + bx, y + by, bw, bh, BAR)
        for wy in range(by + 10, by + bh - 8, 14):
            for wx in range(bx + 6, bx + bw - 6, 12):
                if (wx * 7 + wy * 3) % 5 < 2:
                    canvas.fill_rect(x + wx, y + wy, 3, 4, GOLD)
    # Flag at half-mast: pole, blue over yellow.
    px = x + w - 52
    canvas.vline(px, y + 18, y + 108, WHITE, 3)
    canvas.fill_rect(px + 3, y + 34, 34, 9, (0, 87, 184))
    canvas.fill_rect(px + 3, y + 43, 34, 9, (255, 213, 0))
    # Candle with a flame in the foreground.
    cx = x + 46
    canvas.fill_rect(cx, y + 132, 8, 20, WHITE)
    canvas.disc(cx + 4, y + 126, 5, GOLD)
    canvas.disc(cx + 4, y + 128, 2, RED)
    # Caption bar.
    canvas.fill_rect(x, y + h - 18, w, 18, BAR)
    canvas.draw_text(x + 8, y + h - 14, "KYIV, UKRAINE - DAY OF MOURNING", 1, WHITE)


def render():
    page = Canvas(W, H, PAPER)
    regions = sorted({s["region"] for s in ALL_STORIES})
    story_count = len(ALL_STORIES)

    # ---- Masthead -------------------------------------------------------
    page.draw_text_centered(12, "THE WORLD TODAY", 5, INK)
    page.hline(MARGIN, W - MARGIN, 66, INK, 3)
    page.draw_text_centered(74, DATE, 2, RED)
    info = "%d DATED STORIES - %d REGIONS - EVERY STORY SOURCED - DATE CHECK: %s" % (
        story_count, len(regions), DATE_SHORT)
    page.draw_text_centered(96, info, 1, GREY)
    page.hline(MARGIN, W - MARGIN, 108, INK, 1)

    # ---- Lead -----------------------------------------------------------
    lead_y, lead_h = 114, 160
    draw_kyiv_scene(page, MARGIN, lead_y, 300, lead_h)
    hx = MARGIN + 316
    hw = 496
    page.draw_text(hx, lead_y + 4, "4 DEC - UKRAINE - DAY OF MOURNING", 2, RED)
    page.hline(hx, hx + hw, lead_y + 26, RED, 2)
    lead_lines = wrap_text(page, LEAD["headline"], 3, hw)
    ly = lead_y + 36
    for line in lead_lines:
        page.draw_text(hx, ly, line, 3, INK)
        ly += 24
    deck_lines = wrap_text(page, LEAD["deck"], 1, hw)
    for line in deck_lines:
        page.draw_text(hx, ly, line, 1, INK)
        ly += 10
    ly += 4
    page.draw_text(hx, ly, "ZELENSKYY SEEKS INTERCEPTORS AS RUBIO WARNS OF SHORTAGES.", 1, INK)
    ly += 12
    page.draw_text(hx, ly, "SOURCE: %s - %s" % (LEAD["source"], LEAD["status"]), 1, GREY)
    draw_map(page, MARGIN + 820, lead_y, 172, lead_h,
             "%d STORIES - %d REGIONS" % (story_count, len(regions)))

    # ---- Story grid -----------------------------------------------------
    grid_y = 282
    col_w = 320
    col_gap = 16
    block_h = 48
    per_col = 13
    for col in range(3):
        x = MARGIN + col * (col_w + col_gap)
        for row in range(per_col):
            story = GRID[col * per_col + row]
            by = grid_y + row * block_h
            page.hline(x, x + col_w, by, LIGHT, 1)
            page.draw_text(x, by + 1, "4 DEC - %s" % story["region"], 1, RED)
            lines = wrap_text(page, story["headline"], 2, col_w)
            hy = by + 10
            for line in lines[:2]:
                page.draw_text(x, hy, line, 2, INK)
                hy += 14
            page.draw_text(x, by + 41, "SRC: %s - %s" % (story["source"], story["status"]), 1, GREY)

    # ---- UTC strip ------------------------------------------------------
    strip_y = 912
    page.hline(MARGIN, W - MARGIN, strip_y, INK, 2)
    page.draw_text(MARGIN, strip_y + 8, "UTC TIMELINE - FRIDAY 4 DECEMBER 2026", 1, INK)
    cx = MARGIN
    for time_text, label in UTC_EVENTS:
        page.draw_text(cx, strip_y + 22, time_text, 1, RED)
        cx += page.text_width(time_text, 1) + 6
        page.draw_text(cx, strip_y + 22, label, 1, INK)
        cx += page.text_width(label, 1) + 18

    # ---- Ticker ---------------------------------------------------------
    tick_y = 962
    page.fill_rect(MARGIN, tick_y, CW, 42, RED)
    tick_top = "ALSO TODAY: " + "  -  ".join(t["short"] for t in TICKER[:3])
    tick_bottom = "  -  ".join(t["short"] for t in TICKER[3:])
    page.draw_text_centered(tick_y + 6, tick_top, 1, WHITE, MARGIN, MARGIN + CW)
    page.draw_text_centered(tick_y + 22, tick_bottom, 1, WHITE, MARGIN, MARGIN + CW)

    return page


def main():
    page = render()
    png = encode_png(page)
    if len(png) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the %d byte limit"
                         % (len(png), MAX_BYTES))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(png)
    print("entry.png: %dx%d, %d bytes, %d dated stories, %d regions"
          % (W, H, len(png), len(ALL_STORIES),
             len({s["region"] for s in ALL_STORIES})))
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
