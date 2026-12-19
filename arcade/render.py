# Adapted from TheMysteriousGhost/pixel-profile (MIT, see LICENSE).
from pathlib import Path
from urllib.parse import quote_plus
import json
import os
import random
from xml.sax.saxutils import escape

OUT = "assets"


# ---------------------------------------------------------------- palette
INK = "#1b1035"
CARD = "#1c1433"
CARD_LINE = "#3a2b63"
CREAM = "#fff3d6"
PINK = "#ff77a8"
SAKURA = "#ffb7c5"
SAKURA_DARK = "#ff8fab"
LAVENDER = "#c3a6ff"
CYAN = "#7ae7ff"
MINT = "#8cffc1"
PEACH = "#ffb38a"
YELLOW = "#ffe27a"
MUTED = "#8b7fb8"
WINDOW = "#ffd56b"
BUILDING = "#120822"
SKY = ["#120a26", "#170d2e", "#1d1037", "#241340", "#2d174a", "#381b53",
       "#45205c", "#542564", "#662a6b", "#7a3070"]

CLOUD = "#4a2e73"
PANEL = "#241a42"
MOON_LIGHT = "#fff1c1"
MOON_DARK = "#f2d98d"

# Each theme overrides some of the module-level colours above.
THEMES = {
    "dusk": {},
    "ocean": {
        "INK": "#06202e", "CARD": "#0b2233", "CARD_LINE": "#1f4d66", "PANEL": "#0f2e44",
        "CREAM": "#e8fbff", "PINK": "#3fd0ff", "SAKURA": "#9ff3ff", "SAKURA_DARK": "#5fd8f0",
        "LAVENDER": "#8fb8ff", "CYAN": "#7affd8", "MUTED": "#6f97ad", "WINDOW": "#ffe9a3",
        "BUILDING": "#04121c", "CLOUD": "#1d4a66", "MOON_LIGHT": "#e8fbff", "MOON_DARK": "#b9dff0",
        "SKY": ["#03101c", "#051726", "#071e31", "#0a263c", "#0d2f48", "#103a55",
                "#134662", "#16536f", "#1a617c", "#1e7089"],
    },
    "forest": {
        "INK": "#0e1f12", "CARD": "#13241a", "CARD_LINE": "#2f5236", "PANEL": "#182e20",
        "CREAM": "#f2ffe6", "PINK": "#9be564", "SAKURA": "#ffd36e", "SAKURA_DARK": "#f0a93c",
        "LAVENDER": "#c8f08f", "CYAN": "#8ff0c8", "MUTED": "#7d9f84", "WINDOW": "#ffd36e",
        "BUILDING": "#08140b", "CLOUD": "#264a30", "MOON_LIGHT": "#f6ffd9", "MOON_DARK": "#d7e8a6",
        "SKY": ["#07120a", "#0a170d", "#0d1d11", "#102315", "#132a19", "#17321e",
                "#1b3a23", "#204329", "#254c2f", "#2b5636"],
    },
    "sunset": {
        "INK": "#2a0f17", "CARD": "#2a1220", "CARD_LINE": "#5c2b3e", "PANEL": "#36172a",
        "CREAM": "#fff1e0", "PINK": "#ff8a5c", "SAKURA": "#ffc27a", "SAKURA_DARK": "#ff9e5c",
        "LAVENDER": "#ffb3c7", "CYAN": "#ffe27a", "MUTED": "#b08a99", "WINDOW": "#ffe27a",
        "BUILDING": "#1a0710", "CLOUD": "#6b2c47", "MOON_LIGHT": "#fff4d6", "MOON_DARK": "#ffd59a",
        "SKY": ["#1c0a24", "#2a0e2c", "#3a1233", "#4c1739", "#601c3d", "#76223f",
                "#8d2a40", "#a5343f", "#bd423d", "#d4533a"],
    },
    "mono": {
        "INK": "#111111", "CARD": "#161616", "CARD_LINE": "#3a3a3a", "PANEL": "#1e1e1e",
        "CREAM": "#f2f2f2", "PINK": "#9a9a9a", "SAKURA": "#d0d0d0", "SAKURA_DARK": "#a8a8a8",
        "LAVENDER": "#c8c8c8", "CYAN": "#e6e6e6", "MUTED": "#8a8a8a", "WINDOW": "#e0e0e0",
        "BUILDING": "#0a0a0a", "CLOUD": "#2e2e2e", "MOON_LIGHT": "#f2f2f2", "MOON_DARK": "#c4c4c4",
        "MINT": "#dcdcdc", "PEACH": "#bdbdbd", "YELLOW": "#efefef",
        "SKY": ["#0b0b0b", "#0f0f0f", "#131313", "#171717", "#1b1b1b", "#202020",
                "#252525", "#2a2a2a", "#303030", "#363636"],
    },
}


def apply_theme(name):
    """Swap the module-level palette for theme `name`."""
    globals().update(THEMES[name])
    globals()["CHIP_COLORS"] = [CYAN, YELLOW, MINT, LAVENDER, PEACH, SAKURA]


# ---------------------------------------------------------------- 5x7 pixel font
FONT = {
    "A": [" ### ", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "B": ["#### ", "#   #", "#   #", "#### ", "#   #", "#   #", "#### "],
    "C": [" ### ", "#   #", "#    ", "#    ", "#    ", "#   #", " ### "],
    "D": ["#### ", "#   #", "#   #", "#   #", "#   #", "#   #", "#### "],
    "E": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#####"],
    "F": ["#####", "#    ", "#    ", "#### ", "#    ", "#    ", "#    "],
    "G": [" ### ", "#   #", "#    ", "# ###", "#   #", "#   #", " ####"],
    "H": ["#   #", "#   #", "#   #", "#####", "#   #", "#   #", "#   #"],
    "I": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "#####"],
    "J": ["  ###", "   # ", "   # ", "   # ", "   # ", "#  # ", " ##  "],
    "K": ["#   #", "#  # ", "# #  ", "##   ", "# #  ", "#  # ", "#   #"],
    "L": ["#    ", "#    ", "#    ", "#    ", "#    ", "#    ", "#####"],
    "M": ["#   #", "## ##", "# # #", "# # #", "#   #", "#   #", "#   #"],
    "N": ["#   #", "##  #", "# # #", "#  ##", "#   #", "#   #", "#   #"],
    "O": [" ### ", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "P": ["#### ", "#   #", "#   #", "#### ", "#    ", "#    ", "#    "],
    "Q": [" ### ", "#   #", "#   #", "#   #", "# # #", "#  # ", " ## #"],
    "R": ["#### ", "#   #", "#   #", "#### ", "# #  ", "#  # ", "#   #"],
    "S": [" ####", "#    ", "#    ", " ### ", "    #", "    #", "#### "],
    "T": ["#####", "  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "  #  "],
    "U": ["#   #", "#   #", "#   #", "#   #", "#   #", "#   #", " ### "],
    "V": ["#   #", "#   #", "#   #", "#   #", "#   #", " # # ", "  #  "],
    "W": ["#   #", "#   #", "#   #", "# # #", "# # #", "## ##", "#   #"],
    "X": ["#   #", "#   #", " # # ", "  #  ", " # # ", "#   #", "#   #"],
    "Y": ["#   #", "#   #", " # # ", "  #  ", "  #  ", "  #  ", "  #  "],
    "Z": ["#####", "    #", "   # ", "  #  ", " #   ", "#    ", "#####"],
    "0": [" ### ", "#   #", "#  ##", "# # #", "##  #", "#   #", " ### "],
    "1": ["  #  ", " ##  ", "  #  ", "  #  ", "  #  ", "  #  ", " ### "],
    "2": [" ### ", "#   #", "    #", "   # ", "  #  ", " #   ", "#####"],
    "3": ["#####", "   # ", "  #  ", "   # ", "    #", "#   #", " ### "],
    "4": ["   # ", "  ## ", " # # ", "#  # ", "#####", "   # ", "   # "],
    "5": ["#####", "#    ", "#### ", "    #", "    #", "#   #", " ### "],
    "6": ["  ## ", " #   ", "#    ", "#### ", "#   #", "#   #", " ### "],
    "7": ["#####", "    #", "   # ", "  #  ", " #   ", " #   ", " #   "],
    "8": [" ### ", "#   #", "#   #", " ### ", "#   #", "#   #", " ### "],
    "9": [" ### ", "#   #", "#   #", " ####", "    #", "   # ", " ##  "],
    " ": ["     "] * 7,
    ">": ["#    ", " #   ", "  #  ", "   # ", "  #  ", " #   ", "#    "],
    "_": ["     "] * 6 + ["#####"],
    ".": ["     "] * 5 + [" ##  ", " ##  "],
    ":": ["     ", " ##  ", " ##  ", "     ", " ##  ", " ##  ", "     "],
    "/": ["    #", "    #", "   # ", "  #  ", " #   ", "#    ", "#    "],
    "-": ["     ", "     ", "     ", "#####", "     ", "     ", "     "],
    "!": ["  #  ", "  #  ", "  #  ", "  #  ", "  #  ", "     ", "  #  "],
    "?": [" ### ", "#   #", "    #", "   # ", "  #  ", "     ", "  #  "],
    "*": ["     ", " # # ", "#####", "#####", " ### ", "  #  ", "     "],  # heart
    "&": [" ##  ", "#  # ", "# #  ", " #   ", "# # #", "#  # ", " ## #"],
    "(": ["   # ", "  #  ", " #   ", " #   ", " #   ", "  #  ", "   # "],
    ")": [" #   ", "  #  ", "   # ", "   # ", "   # ", "  #  ", " #   "],
    "[": [" ### ", " #   ", " #   ", " #   ", " #   ", " #   ", " ### "],
    "]": [" ### ", "   # ", "   # ", "   # ", "   # ", "   # ", " ### "],
    "<": ["    #", "   # ", "  #  ", " #   ", "  #  ", "   # ", "    #"],
    "+": ["     ", "  #  ", "  #  ", "#####", "  #  ", "  #  ", "     "],
    "=": ["     ", "     ", "#####", "     ", "#####", "     ", "     "],
    ",": ["     "] * 5 + ["  #  ", " #   "],
    "'": ["  #  ", "  #  ", "     ", "     ", "     ", "     ", "     "],
    "#": [" # # ", " # # ", "#####", " # # ", "#####", " # # ", " # # "],
    "@": [" ### ", "#   #", "# ###", "# # #", "# ###", "#    ", " ####"],
    "$": ["  #  ", " ####", "# #  ", " ### ", "  # #", "#### ", "  #  "],
    "%": ["##  #", "##  #", "   # ", "  #  ", " #   ", "#  ##", "#  ##"],
    "|": ["  #  "] * 7,
    "~": ["     ", "     ", " #   ", "# # #", "   # ", "     ", "     "],
    "·": ["     ", "     ", "     ", "  #  ", "     ", "     ", "     "],
}
for ch, rows in FONT.items():
    assert len(rows) == 7 and all(len(r) == 5 for r in rows), ch


def text_width(s, px, gap=1):
    return (len(s) * (5 + gap) - gap) * px


def text_path(s, x, y, px, gap=1):
    """Path data for pixel text with its top-left corner at (x, y)."""
    d = []
    cx = x
    for ch in s.upper():
        for r, row in enumerate(FONT.get(ch, FONT["?"])):
            c = 0
            while c < 5:
                if row[c] == "#":
                    start = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    w = (c - start) * px
                    d.append(f"M{cx + start * px} {y + r * px}h{w}v{px}h{-w}z")
                else:
                    c += 1
        cx += (5 + gap) * px
    return "".join(d)


def sprite_paths(rows, x, y, px):
    """Path data per colour key for a sprite given as strings; '.' is empty."""
    out = {}
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            key = row[c]
            if key == ".":
                c += 1
                continue
            start = c
            while c < len(row) and row[c] == key:
                c += 1
            w = (c - start) * px
            out.setdefault(key, []).append(f"M{x + start * px} {y + r * px}h{w}v{px}h{-w}z")
    return {k: "".join(v) for k, v in out.items()}


# ---------------------------------------------------------------- characters
# O outline, W body, S shade, B blush/cheeks, E eye, H eye highlight
CHARACTERS = {
    "ghost": {
        "rows": [
            ".....OOOOOO.....",
            "...OOWWWWWWOO...",
            "..OWWWWWWWWWWO..",
            ".OWWWWWWWWWWWWO.",
            ".OWWWWWWWWWWWWO.",
            ".OWWWHEWWWHEWWO.",
            ".OWWWEEWWWEEWWO.",
            ".OWBBWWWWWWWBBO.",
            ".OWWWWWWWWWWWWO.",
            ".OWWWWWWWWWWWSO.",
            ".OWWWWWWWWWWWSO.",
            ".OWWWWWWWWWWSSO.",
            ".OWWWWWWWWWWWSO.",
            ".OWWOOOWWOOOWSO.",
            "..OO...OO...OO..",
            "................",
        ],
        "colors": {"O": "#2a1747", "W": "#f4f1ff", "S": "#c9c1f0", "B": "#ff8fab"},
    },
    "cat": {
        "rows": [
            "................",
            "..O..........O..",
            ".OWO........OWO.",
            ".OWWO......OWWO.",
            ".OWWWOOOOOOWWWO.",
            ".OWWWWWWWWWWWWO.",
            ".OWWHEWWWWHEWWO.",
            ".OWWEEWWWWEEWWO.",
            ".OWBBWWOOWWBBWO.",
            ".OWWWWWWWWWWWWO.",
            "..OWWWWWWWWWWO..",
            "..OWWWWWWWWWSO..",
            "..OWSWWWWWWSSO..",
            "..OWWOOWWOOWSO..",
            "...OO..OO..OO...",
            "................",
        ],
        "colors": {"O": "#2b1a12", "W": "#ffcf8a", "S": "#e9a35c", "B": "#ff8fab"},
    },
    "slime": {
        "rows": [
            "................",
            "................",
            "................",
            "......OOOO......",
            "....OOWWWWOO....",
            "...OWWWWWWWWO...",
            "..OWWHWWWWHWWO..",
            "..OWWEWWWWEWWO..",
            ".OWWWEWWWWEWWWO.",
            ".OWBBWWWWWWBBWO.",
            ".OWWWWWOOWWWWWO.",
            "OWWWWWWWWWWWWSSO",
            "OWWWWWWWWWWWSSSO",
            "OSWWWWWWWWWWSSSO",
            ".OOOOOOOOOOOOOO.",
            "................",
        ],
        "colors": {"O": "#123d2b", "W": "#8cffc1", "S": "#4fd39a", "B": "#ff8fab"},
    },
    "robot": {
        "rows": [
            ".......OO.......",
            ".......OO.......",
            "....OOOOOOOO....",
            "...OWWWWWWWWO...",
            "..OWWWWWWWWWWO..",
            "..OWHEWWWWHEWO..",
            "..OWEEWWWWEEWO..",
            "..OWWWWWWWWWWO..",
            "..OWWOOOOOOWWO..",
            "..OWWWWWWWWWSO..",
            "...OOOOOOOOOO...",
            "....OWWWWWWO....",
            "...OWWSWWSWWO...",
            "...OWWWWWWWSO...",
            "....OO....OO....",
            "................",
        ],
        "colors": {"O": "#1b2236", "W": "#c9d3e8", "S": "#8f9bb8", "B": "#7ae7ff"},
    },
}
for _name, _c in CHARACTERS.items():
    assert len(_c["rows"]) == 16 and all(len(r) == 16 for r in _c["rows"]), _name

CHARACTER = "ghost"


def mascot(x, y, px, bob=6, blink_dur="4s"):
    """The chosen character, bobbing in pixel steps and blinking."""
    rows = CHARACTERS[CHARACTER]["rows"]
    colors = CHARACTERS[CHARACTER]["colors"]
    body = [row.replace("E", "W").replace("H", "W") for row in rows]
    eyes_open = ["".join(ch if ch in "EH" else "." for ch in row) for row in rows]
    # Closed eyes: a single line on the lowest eye row, across every eye column.
    eye_rows = [r for r, row in enumerate(rows) if "E" in row]
    eye_cols = {c for row in rows for c, ch in enumerate(row) if ch in "EH"}
    eyes_closed = ["." * 16 for _ in rows]
    eyes_closed[eye_rows[-1]] = "".join("E" if c in eye_cols else "." for c in range(16))
    parts = sprite_paths(body, 0, 0, px)
    op = sprite_paths(eyes_open, 0, 0, px)
    cl = sprite_paths(eyes_closed, 0, 0, px)
    s = [f'<g transform="translate({x} {y})"><g>',
         f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-bob};0 {-2 * bob};0 {-bob}" '
         f'dur="1.6s" calcMode="discrete" repeatCount="indefinite"/>']
    for key in "OWSB":
        if key in parts:
            s.append(f'<path d="{parts[key]}" fill="{colors[key]}"/>')
    s.append(f'<g><animate attributeName="opacity" values="1;0;1" keyTimes="0;0.92;0.97" dur="{blink_dur}" '
             f'calcMode="discrete" repeatCount="indefinite"/>'
             f'<path d="{op["E"]}" fill="{INK}"/>'
             + (f'<path d="{op["H"]}" fill="#ffffff"/>' if "H" in op else "") + "</g>")
    s.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;0" keyTimes="0;0.92;0.97" dur="{blink_dur}" '
             f'calcMode="discrete" repeatCount="indefinite"/><path d="{cl["E"]}" fill="{INK}"/></g>')
    s.append("</g></g>")
    return "".join(s)


CLOUD = [
    "......######..........",
    "...############.......",
    "..################....",
    ".######################",
    "########################",
]
PETAL = [".P", "PD"]
SPARKLE = ["..#..", "..#..", "##.##", "..#..", "..#.."]
MOON = 9  # radius in cells


def stars(rng, n, w, h, top=0, avoid=()):
    """Twinkling pixel stars, kept out of the `avoid` boxes (x0, y0, x1, y1)."""
    s = []
    for _ in range(n):
        while True:
            x = rng.randrange(0, w // 4) * 4
            y = top + rng.randrange(0, h // 4) * 4
            if not any(x0 - 8 <= x <= x1 + 8 and y0 - 8 <= y <= y1 + 8 for x0, y0, x1, y1 in avoid):
                break
        size = rng.choice([4, 4, 4, 8])
        dur = round(rng.uniform(1.4, 4.0), 1)
        begin = round(rng.uniform(0, 3), 1)
        color = rng.choice([CREAM, CREAM, "#ffffff", LAVENDER, CYAN])
        s.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{color}">'
                 f'<animate attributeName="opacity" values="1;0.25;1" dur="{dur}s" begin="-{begin}s" '
                 f'calcMode="discrete" repeatCount="indefinite"/></rect>')
    return "".join(s)


def sparkle(x, y, px, color, dur, begin):
    p = sprite_paths(SPARKLE, x, y, px)["#"]
    return (f'<path d="{p}" fill="{color}"><animate attributeName="opacity" values="1;0;0;1" '
            f'keyTimes="0;0.4;0.8;1" dur="{dur}s" begin="-{begin}s" calcMode="discrete" repeatCount="indefinite"/></path>')


def svg(w, h, body, label):
    label = escape(label, {'"': "&quot;"})
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}">{body}</svg>\n')


def fit_px(text, max_width, largest, smallest=1):
    """Largest pixel scale at which `text` fits in `max_width`."""
    for px in range(largest, smallest - 1, -1):
        if text_width(text, px) <= max_width:
            return px
    return smallest


def clean(text):
    """Uppercase, and replace characters the pixel font cannot draw with '?'."""
    return "".join(ch if ch in FONT else "?" for ch in str(text).upper())


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"{name}: {len(content) / 1024:.1f} KB")

def chip(x, y, label, color, px=2):
    tw = text_width(label, px)
    w = tw + 16
    return (f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="9" fill="{color}"/>'
            f'<path d="{text_path(label, x + 8, y + 9, px)}" fill="{INK}"/>'), w


CHIP_COLORS = [CYAN, YELLOW, MINT, LAVENDER, PEACH, SAKURA]


def status_card(cfg):
    W, H = 1200, 500
    cx, cy, cw, ch = 24, 16, W - 48, H - 44
    rows_x, val_x = 400, 560
    body = [
        '<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="120%">'
        f'<feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000000" flood-opacity="0.35"/></filter></defs>',
        f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="24" fill="{CARD}" stroke="{CARD_LINE}" stroke-width="2"/>',
        # title bar, figma-style
        f'<rect x="{cx + 24}" y="{cy + 22}" width="14" height="14" rx="4" fill="{PINK}"/>',
        f'<rect x="{cx + 46}" y="{cy + 22}" width="14" height="14" rx="4" fill="{YELLOW}"/>',
        f'<rect x="{cx + 68}" y="{cy + 22}" width="14" height="14" rx="4" fill="{MINT}"/>',
        f'<path d="{text_path(clean(cfg["card_title"]), (W - text_width(clean(cfg["card_title"]), 2)) // 2, cy + 22, 2)}" fill="{MUTED}"/>',
        f'<rect x="{cx}" y="{cy + 56}" width="{cw}" height="2" fill="{CARD_LINE}"/>',
        # left panel
        f'<rect x="{cx + 40}" y="{cy + 90}" width="300" height="300" rx="20" fill="{PANEL}" stroke="{CARD_LINE}" stroke-width="2"/>',
    ]
    rng = random.Random(3)
    body.append(stars(rng, 10, 260, 120, top=cy + 104).replace('<rect x="', f'<rect transform="translate({cx + 60} 0)" x="'))
    body.append(mascot(cx + 40 + (300 - 160) // 2, cy + 150, 10, bob=5, blink_dur="3.4s"))
    plate, pw = chip(0, 0, clean(cfg["player"])[:16], PINK)
    body.append(f'<g transform="translate({cx + 40 + (300 - pw) // 2} {cy + 340})">{plate}</g>')
    body.append(sparkle(cx + 64, cy + 112, 4, LAVENDER, 2.4, 0.2))
    body.append(sparkle(cx + 296, cy + 150, 4, CYAN, 3.0, 1.3))

    y0, step = cy + 98, 50
    right = cx + cw - 30
    fields = [(clean(k)[:8], clean(v)) for k, v in cfg["fields"][:3]]
    labels = [k for k, _ in fields] + ["STACK", "STATUS", "QUEST", "NEXT"]
    for i, lab in enumerate(labels):
        body.append(f'<path d="{text_path(lab, rows_x, y0 + i * step + 4, 2)}" fill="{MUTED}"/>')

    def value(text, row, color=CREAM, x=val_x):
        px = fit_px(text, right - x, 3, 2)
        body.append(f'<path d="{text_path(text, x, y0 + row * step + (3 - px) * 3, px)}" fill="{color}"/>')

    for i, (_, v) in enumerate(fields):
        value(v, i)
    row = len(fields)
    x = val_x
    for i, lab in enumerate(clean(s) for s in cfg["stack"]):
        c, w = chip(x, y0 + row * step - 6, lab, CHIP_COLORS[i % len(CHIP_COLORS)])
        if x + w > right:
            raise ValueError("Too many stack chips. Shorten names in status.json.")
        body.append(c)
        x += w + 6
    sy = y0 + (row + 1) * step
    body.append(f'<rect x="{val_x}" y="{sy + 4}" width="12" height="12" fill="{MINT}">'
                f'<animate attributeName="opacity" values="1;0.2" dur="1.2s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    value(clean(cfg["status"]), row + 1, MINT, val_x + 26)
    value(clean(cfg["quest"]), row + 2)
    # pixel loading bar
    by = y0 + (row + 3) * step - 2
    segs, sw = 24, 16
    body.append(f'<rect x="{val_x - 4}" y="{by - 4}" width="{segs * (sw + 4) + 4}" height="30" rx="6" fill="none" stroke="{CARD_LINE}" stroke-width="2"/>')
    body.append(f'<clipPath id="bar"><rect x="{val_x}" y="{by}" height="22" width="0">'
                f'<animate attributeName="width" values="{";".join(str(i * (sw + 4)) for i in range(segs + 1))};{segs * (sw + 4)}" '
                f'dur="5s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
    seg_path = "".join(f"M{val_x + i * (sw + 4)} {by}h{sw}v22h{-sw}z" for i in range(segs))
    body.append(f'<path d="{seg_path}" fill="{PINK}" clip-path="url(#bar)"/>')
    body.append(f'<path d="{text_path("LOADING", val_x + segs * (sw + 4) + 20, by + 4, 2)}" fill="{MUTED}">'
                f'<animate attributeName="opacity" values="1;0.3" dur="0.8s" calcMode="discrete" repeatCount="indefinite"/></path>')
    summary = ", ".join(f"{k}: {v}" for k, v in cfg["fields"][:3])
    label = (f"Player status. {summary}. Stack: {', '.join(cfg['stack'])}. "
             f"Status: {cfg['status']}. Quest: {cfg['quest']}.")
    write("status.svg", svg(W, H, "".join(body), label))


def main():
    global OUT, CHARACTER
    OUT = Path(__file__).resolve().parent
    cfg = json.loads((OUT / 'status.json').read_text(encoding='utf-8'))
    apply_theme(cfg['theme'])
    CHARACTER = cfg['character']
    for key in ('status', 'quest'):
        value = cfg[key]
        if not 1 <= len(value) <= 46 or clean(value) != value.upper():
            raise ValueError(f"Use 1-46 pixel font characters for {key} (English).")
    status_card(cfg)

    lines = ['Player 01 connected!', 'Main Quest: ' + cfg['quest']]
    if cfg.get('future_plan'):
        lines.append('Future Plan: ' + cfg['future_plan'])
    encoded = ';'.join(quote_plus(line) for line in lines)
    alt = escape(' · '.join(lines), {'"': '&quot;'})
    url = ('https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=23'
           '&duration=2700&pause=1100&color=9680FF&center=true&vCenter=true&width=620&lines=')
    block = f'  <a href="https://jietiDdd.github.io/"><img alt="{alt}" width="620" src="{url}{encoded}" /></a>'
    path = OUT.parent / 'README.md'
    source = path.read_text(encoding='utf-8')
    start, end = '<!-- player:typing -->', '<!-- /player:typing -->'
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) > source.index(end):
        raise ValueError('Check player:typing markers in README.md')
    before = source.split(start)[0]
    after = source.split(end)[1]
    path.write_text(f'{before}{start}\n{block}\n  {end}{after}', encoding='utf-8')


if __name__ == '__main__':
    main()
