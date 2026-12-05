"""Generate the pixel-art SVGs for this profile README ("Candy Pop" theme).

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

# ---------- palette ----------
INK = "#29366f"     # navy outlines and text
WHITE = "#ffffff"
YELLOW = "#ffcd75"
PEACH = "#ff9f5a"
MINT = "#8fe3c4"
SKY = "#41a6f6"
LILAC = "#a78bfa"
CHECK_A = "#dce8ff"
CHECK_B = "#eef4ff"
PREVIEW_BG = "#f6f1ff"  # only used behind transparent areas in PNG previews

# ---------- font ----------
# Uppercase: 7 rows. Lowercase: up to 9 rows (rows 7-8 are descenders).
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
    "a": [".....", ".....", ".###.", "....#", ".####", "#...#", ".####"],
    "b": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    "c": [".....", ".....", ".###.", "#....", "#....", "#....", ".###."],
    "d": ["....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"],
    "e": [".....", ".....", ".###.", "#...#", "#####", "#....", ".###."],
    "f": ["..##", ".#..", "###.", ".#..", ".#..", ".#..", ".#.."],
    "g": [".....", ".....", ".####", "#...#", "#...#", "#...#", ".####", "....#", ".###."],
    "h": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "i": [".#.", "...", "##.", ".#.", ".#.", ".#.", "###"],
    "j": ["..#", "...", ".##", "..#", "..#", "..#", "..#", "#.#", ".#."],
    "k": ["#...", "#...", "#..#", "#.#.", "##..", "#.#.", "#..#"],
    "l": ["##.", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "m": [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"],
    "n": [".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"],
    "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    "p": [".....", ".....", "####.", "#...#", "#...#", "#...#", "####.", "#....", "#...."],
    "q": [".....", ".....", ".####", "#...#", "#...#", "#...#", ".####", "....#", "....#"],
    "r": [".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."],
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
    "t": [".#..", ".#..", "###.", ".#..", ".#..", ".#..", "..##"],
    "u": [".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####"],
    "v": [".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."],
    "x": [".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    "y": [".....", ".....", "#...#", "#...#", "#...#", "#...#", ".####", "....#", ".###."],
    "z": [".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"],
    ",": ["..", "..", "..", "..", "..", ".#", "#."],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    ".": [".", ".", ".", ".", ".", ".", "#"],
    "-": ["...", "...", "...", "###", "...", "...", "..."],
    "*": [".", ".", ".", "#", ".", ".", "."],  # middle dot
    ">": ["#...", ".#..", "..#.", "...#", "..#.", ".#..", "#..."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}

# ---------- sprites (D/M/S/L = palette slots, "." = transparent) ----------
# The owl from nathanle.info's logo; O = eyes.
OWL = [
    "DD........................................DD",
    "DDDDD..................................DDDDD",
    ".DDDDDDD............................DDDDDDD.",
    ".DDD.DDDDDD......................DDDDDD.DDD.",
    ".DDD....DDDDD..................DDDDD....DDD.",
    ".DDD......DDDDDD............DDDDDD......DDD.",
    "..DDD.......DDDDD..........DDDDD.......DDD..",
    "..DDD.........DDDDD......DDDDD.........DDD..",
    "..DDD.........DDDDDD....DDDDDD.........DDD..",
    "..DDD...........DDDD....DDDD...........DDD..",
    "..DDD...........DDDD....DDDD...........DDD..",
    "..DDD...........DDDD.DD.DDDD...........DDD..",
    "..DDD............DDDDDDDDDD............DDD..",
    "...DDD...........DDDDDDDDDD...........DDD...",
    "...DDD..DDDDDDD..DDDD..DDDD..DDDDDDD..DDD...",
    "...DDD.DDDDDDDDDDDDDD..DDDDDDDDDDDDDD.DDD...",
    "...DDDDDDDDOOODDDDDDD..DDDDDDDOOODDDDDDDD...",
    "...DDDDDD.OOOOODDDDDD..DDDDDDOOOOO.DDDDDD...",
    "...DDDDDD.OOOOODDDDDDDDDDDDDDOOOOO.DDDDDD...",
    "...DDDDDD.OOOOODDDDDDDDDDDDDDOOOOO.DDDDDD...",
    "...DDDDDD..OOODDDDDDDDDDDDDDDDOOO..DDDDDD...",
    "...DDDDDDD...DDDDDDDDDDDDDDDDDD...DDDDDDD...",
    "...DDD.DDDDDDDDDDDDDDDDDDDDDDDDDDDDDD.DDD...",
    "...DDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDD..DDD...",
    ".........DDDDD......DDDD......DDDDD.........",
    ".....................DD.....................",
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


def glyph(ch):
    return FONT.get(ch, FONT[" "])


def width(s, scale=1, bold=False):
    if not s:
        return 0
    return sum((len(glyph(c)[0]) + 1) * scale for c in s) - scale + (1 if bold else 0)


def wrap(text, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if width(trial) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w, h, bg=None):
        self.w, self.h, self.bg = w, h, bg
        self.px = {}
        self.anim = []  # (svg element, [(x, y, color)] for the preview)

    def put(self, x, y, color):
        self.px[(x, y)] = color

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.put(xx, yy, color)

    def box(self, x, y, w, h, fill, border=None, t=1, shadow=None, s=0):
        """Pixel box with notched corners, optional offset drop shadow."""
        if shadow:
            self._notched(x + s, y + s, w, h, t, shadow)
        if border:
            self._notched(x, y, w, h, t, border)
            self.rect(x + t, y + t, w - 2 * t, h - 2 * t, fill)
        else:
            self._notched(x, y, w, h, t, fill)

    def _notched(self, x, y, w, h, t, color):
        self.rect(x + t, y, w - 2 * t, h, color)
        self.rect(x, y + t, t, h - 2 * t, color)
        self.rect(x + w - t, y + t, t, h - 2 * t, color)

    def text(self, s, x, y, color, scale=1, bold=False):
        for ch in s:
            g = glyph(ch)
            for r, row in enumerate(g):
                for c, v in enumerate(row):
                    if v == "#":
                        self.rect(x + c * scale, y + r * scale, scale, scale, color)
                        if bold:
                            self.rect(x + c * scale + 1, y + r * scale, scale, scale, color)
            x += (len(g[0]) + 1) * scale
        return x

    def sprite(self, rows, pal, x, y, scale=1):
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v in pal:
                    self.rect(x + c * scale, y + r * scale, scale, scale, pal[v])

    def svg(self, px_size):
        out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w * px_size}" height="{self.h * px_size}" shape-rendering="crispEdges">'
        ]
        if self.bg:
            out.append(f'<rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>')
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

    def save(self, name, px_size=4):
        (OUT / f"{name}.svg").write_text(self.svg(px_size), encoding="utf-8")
        if PREVIEW:
            from PIL import Image

            PREVIEW.mkdir(parents=True, exist_ok=True)
            rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
            img = Image.new("RGB", (self.w, self.h), rgb(self.bg or PREVIEW_BG))
            pixels = dict(self.px)
            for _, extra in self.anim:
                for x, y, col in extra:
                    pixels[(x, y)] = col
            for (x, y), col in pixels.items():
                if 0 <= x < self.w and 0 <= y < self.h:
                    img.putpixel((x, y), rgb(col))
            img.resize((self.w * 4, self.h * 4), Image.NEAREST).save(PREVIEW / f"{name}.png")
        print(f"{name}: {self.w}x{self.h}")


# ---------- banner ----------
def banner():
    t, s = 2, 3  # border thickness, shadow offset
    title = "HI, I'M NATHAN"
    sub1 = "SECURITY ENGINEER * HOUSTON, TX"
    sub2 = "BUILDING SMALL TOOLS FOR THE HOME"
    tx = 14 + len(OWL[0]) + 12
    cursor_x = tx + width(title, 2) + 4
    sub2_w = width("> " + sub2) + 1
    box_w = max(cursor_x + 10, tx + width(sub1) + 3, tx + sub2_w + 3) + 14
    box_h = 72
    c = Canvas(box_w + s, box_h + s)

    c.box(0, 0, box_w, box_h, CHECK_B, border=INK, t=t, shadow=PEACH, s=s)
    for y in range(t, box_h - t):
        for x in range(t, box_w - t):
            if ((x - t) // 6 + (y - t) // 6) % 2 == 0:
                c.put(x, y, CHECK_A)

    owl_y = (box_h - len(OWL)) // 2
    c.sprite(OWL, {"D": YELLOW, "O": YELLOW}, 16, owl_y + 2)  # offset shadow, like the title
    c.sprite(OWL, {"D": INK, "O": PEACH}, 14, owl_y)

    c.text(title, tx + 2, 14, YELLOW, scale=2)
    c.text(title, tx, 12, INK, scale=2)

    c.rect(tx - 3, 34, width(sub1) + 6, 13, WHITE)
    c.text(sub1, tx, 37, INK)
    c.rect(tx - 3, 50, sub2_w + 6, 13, INK)
    c.text(">", tx, 53, YELLOW)
    c.text(sub2, tx + width("> ") + 1, 53, WHITE)

    blink = [(cursor_x + dx, 12 + dy, PEACH) for dx in range(10) for dy in range(14)]
    c.anim.append((
        f'<rect x="{cursor_x}" y="12" width="10" height="14" fill="{PEACH}">'
        '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
        'dur="1.1s" repeatCount="indefinite"/></rect>',
        blink,
    ))

    # twinkling sparkles (plus shapes) in empty spots
    busy = [
        (12, owl_y - 2, len(OWL[0]) + 4, len(OWL) + 4),    # owl
        (tx - 5, 10, cursor_x + 12 - (tx - 5), 18),         # title + cursor
        (tx - 5, 32, max(width(sub1), sub2_w) + 10, 33),    # subtitles
    ]

    def free(x, y):
        if x < t + 2 or y < t + 2 or x + 3 > box_w - t - 2 or y + 3 > box_h - t - 2:
            return False
        return not any(bx - 3 <= x <= bx + bw + 1 and by - 3 <= y <= by + bh + 1 for bx, by, bw, bh in busy)

    rng = random.Random(11)
    colors = [PEACH, SKY, YELLOW, MINT, LILAC]
    n, tries = 0, 0
    while n < 9 and tries < 5000:
        tries += 1
        x, y = rng.randrange(t + 2, box_w - 6), rng.randrange(t + 2, box_h - 6)
        if not free(x, y):
            continue
        busy.append((x - 4, y - 4, 11, 11))
        col = colors[n % len(colors)]
        dur = round(rng.uniform(1.8, 3.2), 1)
        begin = round(rng.uniform(0, 2.5), 1)
        pts = [(x + 1, y, col), (x, y + 1, col), (x + 1, y + 1, WHITE), (x + 2, y + 1, col), (x + 1, y + 2, col)]
        rects = "".join(f'<rect x="{px}" y="{py}" width="1" height="1" fill="{pc}"/>' for px, py, pc in pts)
        c.anim.append((
            f'<g>{rects}<animate attributeName="opacity" values="1;0.2;1" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>',
            pts,
        ))
        n += 1
    c.save("banner")


# ---------- section headers ----------
def header(label, name, fill):
    text = "> " + label
    w = width(text) + 12
    c = Canvas(w, 15)
    c.box(0, 0, w, 15, fill, border=INK, t=1)
    c.text(text, 6, 4, INK)
    c.save(name)


# ---------- project cards ----------
CARD_LINES = 6  # description lines reserved on every card so the cards line up
def card(name, rows, pal, tint, accent, desc, tag):
    t, s = 2, 3
    w = 124
    pad = 9
    inner = w - 2 * pad
    lines = wrap(desc, inner)
    y_icon = pad
    y_name = y_icon + 32 + 8 + 8
    y_desc = y_name + 7 + 7
    y_tag = y_desc + max(len(lines), CARD_LINES) * 11 + 5  # same height for every card
    h = y_tag + 13 + pad
    c = Canvas(w + s, h + s)
    c.box(0, 0, w, h, WHITE, border=INK, t=t, shadow=accent, s=s)
    c.rect(pad, y_icon, 40, 40, tint)
    c.sprite(rows, pal, pad + 4, y_icon + 4, scale=2)
    c.text(name, pad, y_name, INK, bold=True)
    for i, line in enumerate(lines):
        c.text(line, pad, y_desc + i * 11, "#3d4a7a")
    c.rect(pad, y_tag, width(tag) + 8, 13, tint)
    c.text(tag, pad + 4, y_tag + 3, INK)
    c.save(f"card-{name}", px_size=3)


# ---------- tool chips ----------
def chips(labels, name, max_w=230):
    gap, chip_h = 5, 13
    fills = ["#ffcfa8", "#ffe3a3", "#b5f0da", "#bfe0ff", "#d9ccff"]
    rows, row, x = [], [], 0
    for lab in labels:
        cw = width(lab) + 10
        if row and x + cw > max_w:
            rows.append(row)
            row, x = [], 0
        row.append((lab, cw))
        x += cw + gap
    rows.append(row)
    w = max(sum(cw for _, cw in r) + gap * (len(r) - 1) for r in rows)
    h = len(rows) * chip_h + (len(rows) - 1) * gap
    c = Canvas(w, h)
    y, i = 0, 0
    for r in rows:
        x = 0
        for lab, cw in r:
            c.box(x, y, cw, chip_h, fills[i % len(fills)], border=INK, t=1)
            c.text(lab, x + 5, y + 3, INK)
            x += cw + gap
            i += 1
        y += chip_h + gap
    c.save(name)


banner()
header("THINGS I'VE BUILT", "built", YELLOW)
header("TOOLS I USE", "tools", MINT)
card("lanledger", ROUTER, {"D": INK, "M": SKY, "S": YELLOW, "L": PEACH}, "#d6ecff", SKY,
     "See every device on your home network, what it is doing, and block what you don't want.",
     "RASPBERRY PI")
card("focus-assistant", LAMP, {"D": INK, "M": PEACH}, "#ffe6d1", PEACH,
     "A desk focus coach with voice commands, an e-ink panel and a camera that notices your phone.",
     "RASPBERRY PI")
card("kitchen-hub", FRIDGE, {"D": INK, "S": WHITE, "M": PEACH, "L": YELLOW}, "#dcf7ec", MINT,
     "Family calendar, chores, groceries and photos for a kitchen screen, edited from your phone.",
     "ANY WINDOWS PC")
chips(["PYTHON", "JAVASCRIPT", "TYPESCRIPT", "JAVA", "POWERSHELL",
       "LINUX", "RASPBERRY PI", "AWS", "GIT"], "tool-chips")
