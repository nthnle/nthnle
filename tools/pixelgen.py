"""Generate the pixel-art SVGs for this profile README.

Usage: python tools/pixelgen.py [preview_dir]
Writes SVGs to assets/. If preview_dir is given, also writes PNG previews there.
"""
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
PREVIEW = Path(sys.argv[1]) if len(sys.argv) > 1 else None
OUT.mkdir(exist_ok=True)

# 4-shade green handheld palette, darkest to lightest
D = "#0f380f"
M = "#306230"
L = "#8bac0f"
S = "#9bbc0f"  # screen background
SHADE = {"D": D, "M": M, "L": L, "S": S}

FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    ",": ["..", "..", "..", "..", "..", ".#", "#."],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    ".": [".", ".", ".", ".", ".", ".", "#"],
    "-": ["...", "...", "...", "###", "...", "...", "..."],
    "*": [".", ".", ".", "#", ".", ".", "."],  # middle dot
    ">": ["#...", ".#..", "..#.", "...#", "..#.", ".#..", "#..."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}

# Sprites use D/M/L/S for palette shades and "." for transparent.
SHIELD = [
    ".DDDDDDDDDDD.",
    "DSSSSSMMMMMMD",
    "DSMMMMMMMMMMD",
    "DSMMMLLLMMMMD",
    "DSMMMLLLMMMMD",
    "DSMMMMLMMMMMD",
    "DSMMMMLMMMMMD",
    "DMMMMMMMMMMMD",
    ".DMMMMMMMMMD.",
    ".DMMMMMMMMMD.",
    "..DMMMMMMMD..",
    "...DMMMMMD...",
    "....DMMMD....",
    ".....DMD.....",
    "......D......",
]

ROUTER = [
    "................",
    "................",
    "..D..........D..",
    "..D...MMMM...D..",
    "..D..M....M..D..",
    "..D....MM....D..",
    "..D..........D..",
    "..D..........D..",
    ".DDDDDDDDDDDDDD.",
    ".DMMMMMMMMMMMMD.",
    ".DMSMSMSMMMMLMD.",
    ".DMMMMMMMMMMMMD.",
    ".DDDDDDDDDDDDDD.",
    "..DD........DD..",
    "................",
    "................",
]

LAMP = [
    "................",
    "........DDDD....",
    ".......DMMMMD...",
    "......DMMMMMMD..",
    ".....DDDDDDDDDD.",
    "......D..M.M.M..",
    ".....D..M..M..M.",
    "....D...........",
    "...D............",
    "...D............",
    "....D...........",
    ".....D..........",
    "......D.........",
    "......D.........",
    "...DDDDDDD......",
    "...DMMMMMD......",
]

FRIDGE = [
    "...DDDDDDDDDD...",
    "...DSSSSSSSSD...",
    "...DSMSSSSDSD...",
    "...DSSSSSSDSD...",
    "...DSSSSSSSSD...",
    "...DDDDDDDDDD...",
    "...DSSSSSSSSD...",
    "...DSSSSSSDSD...",
    "...DSLLSSSDSD...",
    "...DSLLSSSDSD...",
    "...DSSSSSSSSD...",
    "...DSSSSSSSSD...",
    "...DSSSSSSSSD...",
    "...DDDDDDDDDD...",
    "....DD....DD....",
    "................",
]


def width(s, scale=1):
    return sum((len(FONT[c][0]) + 1) * scale for c in s) - scale


class Canvas:
    def __init__(self, w, h, bg=S):
        self.w, self.h, self.bg = w, h, bg
        self.px = {}
        self.anim = []  # (svg element, [(x, y, color)] for the preview)

    def put(self, x, y, color):
        self.px[(x, y)] = color

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.put(xx, yy, color)

    def text(self, s, x, y, color, scale=1):
        for ch in s:
            g = FONT[ch]
            for r, row in enumerate(g):
                for c, v in enumerate(row):
                    if v == "#":
                        self.rect(x + c * scale, y + r * scale, scale, scale, color)
            x += (len(g[0]) + 1) * scale
        return x

    def sprite(self, rows, x, y, scale=1):
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v in SHADE:
                    self.rect(x + c * scale, y + r * scale, scale, scale, SHADE[v])

    def svg(self, px_size=5):
        out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w * px_size}" height="{self.h * px_size}" shape-rendering="crispEdges">',
            f'<rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>',
        ]
        rows = {}
        for (x, y), col in self.px.items():
            rows.setdefault(y, []).append((x, col))
        for y in sorted(rows):
            row = sorted(rows[y])
            i = 0
            while i < len(row):
                x0, col = row[i]
                j = i
                while j + 1 < len(row) and row[j + 1] == (row[j][0] + 1, col):
                    j += 1
                out.append(f'<rect x="{x0}" y="{y}" width="{j - i + 1}" height="1" fill="{col}"/>')
                i = j + 1
        out += [el for el, _ in self.anim]
        out.append("</svg>")
        return "\n".join(out)

    def save(self, name, px_size=5):
        (OUT / f"{name}.svg").write_text(self.svg(px_size), encoding="utf-8")
        if PREVIEW:
            from PIL import Image

            PREVIEW.mkdir(parents=True, exist_ok=True)
            rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
            img = Image.new("RGB", (self.w, self.h), rgb(self.bg))
            pixels = dict(self.px)
            for _, extra in self.anim:
                for x, y, col in extra:
                    pixels[(x, y)] = col
            for (x, y), col in pixels.items():
                if 0 <= x < self.w and 0 <= y < self.h:
                    img.putpixel((x, y), rgb(col))
            img.resize((self.w * 5, self.h * 5), Image.NEAREST).save(PREVIEW / f"{name}.png")
        print(f"{name}: {self.w}x{self.h}")


def frame(c):
    """Thin inset border, like the edge of a handheld screen."""
    c.rect(1, 1, c.w - 2, 1, L)
    c.rect(1, c.h - 2, c.w - 2, 1, L)
    c.rect(1, 1, 1, c.h - 2, L)
    c.rect(c.w - 2, 1, 1, c.h - 2, L)


# ---------- banner ----------
def banner():
    m = 10
    tx = m + 26 + 10
    title = "HI, I'M NATHAN"
    sub1 = "SECURITY ENGINEER * HOUSTON, TX"
    sub2 = "BUILDING SMALL TOOLS FOR THE HOME"
    cursor_x = tx + width(title, 2) + 2
    w = max(cursor_x + 10, tx + width(sub1), tx + width("> ") + 1 + width(sub2)) + m
    h = 60
    c = Canvas(w, h)
    frame(c)
    c.sprite(SHIELD, m, 14, scale=2)
    c.text(title, tx, 11, D, scale=2)
    c.text(sub1, tx, 34, M)
    c.text(">", tx, 44, M)
    c.text(sub2, tx + width("> ") + 1, 44, D)

    blink = [(cursor_x + dx, 11 + dy, D) for dx in range(10) for dy in range(14)]
    c.anim.append((
        f'<rect x="{cursor_x}" y="11" width="10" height="14" fill="{D}">'
        '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
        'dur="1.1s" repeatCount="indefinite"/></rect>',
        blink,
    ))

    # twinkling sparkles in the empty margins
    rng = random.Random(7)
    taken = set(c.px) | {(x, y) for x, y, _ in blink}
    n = 0
    while n < 22:
        x, y = rng.randrange(4, w - 4), rng.randrange(4, h - 4)
        if tx - 4 <= x <= w - 6 and 7 <= y <= 53:
            continue
        if any((x + dx, y + dy) in taken for dx in range(-3, 4) for dy in range(-3, 4)):
            continue
        taken.add((x, y))
        col = rng.choice([L, L, M])
        dur = round(rng.uniform(1.6, 3.8), 1)
        begin = round(rng.uniform(0, 3), 1)
        c.anim.append((
            f'<rect x="{x}" y="{y}" width="1" height="1" fill="{col}">'
            f'<animate attributeName="opacity" values="1;0;1" dur="{dur}s" begin="{begin}s" '
            'repeatCount="indefinite"/></rect>',
            [(x, y, col)],
        ))
        n += 1
    c.save("banner")


# ---------- section headers ----------
def header(label, name):
    w = 6 + width(">") + 3 + width(label) + 6
    c = Canvas(w, 17)
    frame(c)
    c.text(">", 6, 5, M)
    c.text(label, 6 + width(">") + 3, 5, D)
    c.save(name)


# ---------- project icons ----------
def icon(rows, name):
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), name
    c = Canvas(20, 20)
    frame(c)
    c.sprite(rows, 2, 2)
    c.save(name, px_size=3)


# ---------- tool chips ----------
def chips(labels, name, max_w=250):
    pad, gap, chip_h = 4, 4, 13
    rows, row, x = [], [], 0
    for lab in labels:
        cw = width(lab) + pad * 2 + 2
        if row and x + cw > max_w:
            rows.append(row)
            row, x = [], 0
        row.append((lab, cw))
        x += cw + gap
    rows.append(row)
    inner_w = max(sum(cw for _, cw in r) + gap * (len(r) - 1) for r in rows)
    w = inner_w + 12
    h = len(rows) * chip_h + (len(rows) - 1) * gap + 12
    c = Canvas(w, h)
    frame(c)
    y = 6
    for r in rows:
        x = 6
        for lab, cw in r:
            c.rect(x, y, cw, chip_h, D)          # outline
            c.rect(x + 1, y + 1, cw - 2, chip_h - 2, M)  # fill
            c.rect(x + 1, y + chip_h - 2, cw - 2, 1, D)  # bottom shadow
            c.text(lab, x + 1 + pad, y + 3, S)
            x += cw + gap
        y += chip_h + gap
    c.save(name)


banner()
header("THINGS I'VE BUILT", "built")
header("TOOLS I USE", "tools")
icon(ROUTER, "icon-lanledger")
icon(LAMP, "icon-focus-assistant")
icon(FRIDGE, "icon-kitchen-hub")
chips(
    ["PYTHON", "JAVASCRIPT", "TYPESCRIPT", "JAVA", "POWERSHELL",
     "LINUX", "RASPBERRY PI", "DOCKER", "AWS", "GIT"],
    "tool-chips",
)
