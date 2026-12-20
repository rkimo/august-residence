"""Footprint of August's unit (W2H plan, second bedroom removed).

Traced from the builder plan (refs/other units - same footprint/00-floorplan__IMG-C11963983_4.webp),
then changed to match his own plan (refs/his unit/00-floorplan__IMG-C7322280_18.webp):
the wall between the two bedrooms is gone, and the bedroom now runs ~13'8" along the window
with a new wall where it meets the living room. The rest of old bedroom 2 is living space.
All numbers are in feet. Origin = inside corner of the top-left (balcony-side) wall.
x runs right, y runs down (away from the north balcony).
Run: python3 footprint.py  ->  writes footprint.svg
"""

PX_PER_FT = 25.3          # plan scale, checked against the 8'9", 9'1" and 9' dimensions
OX, OY = 255, 472         # plan pixel of the origin


def ft(x, y):
    return round((x - OX) / PX_PER_FT, 2), round((y - OY) / PX_PER_FT, 2)


def rect(x0, y0, x1, y1):
    (a, b), (c, d) = ft(x0, y0), ft(x1, y1)
    return (a, b, c - a, d - b)


# Walls as rectangles (x, y, w, h) in feet
WALLS = {
    "exterior left": rect(237, 462, 255, 1130),
    "bath bottom": rect(237, 1113, 425, 1130),
    "bath right": rect(411, 912, 425, 1130),
    "core wall (behind kitchen)": rect(389, 878, 768, 912),
    "entry left": rect(756, 878, 768, 993),
    "bedroom right (new)": rect(600, 462, 605, 655),
    "bedroom bottom (new)": rect(470, 650, 605, 655),
    "powder left": rect(389, 738, 395, 878),
    "powder top": rect(395, 738, 470, 743),
    "powder right": rect(544, 743, 555, 878),
    "W/D partition": rect(477, 828, 482, 878),
    "bath top (closet side)": rect(310, 907, 320, 912),   # bath door opening 320-385
    "bath top (by powder)": rect(385, 907, 389, 912),
    "closet front": rect(255, 780, 310, 785),
    "column top-right": rect(915, 462, 946, 566),
    "solid wall by column (TV wall)": (24.2, -0.45, 1.95, 0.45),   # slider runs right up to this
    "coat closet": rect(860, 783, 946, 900),
    "entry wall right of door": rect(848, 990, 889, 995),
    "entry wall at glass": rect(910, 1016, 946, 1021),
}

# Angled wall pieces as polygons, points in feet
WALL_POLYS = [
    [ft(889, 990), ft(892, 990), ft(912, 1016), ft(910, 1021), ft(906, 1021), ft(887, 995)],  # entry jog
]

# Walls in the builder plan that are gone in his unit (old second bedroom)
REMOVED = {
    "bed 1 / bed 2 wall": rect(477, 462, 482, 657),
    "bed 2 right": rect(712, 462, 717, 662),
}

# Window / glass lines: (x0, y0, x1, y1)
def line(x0, y0, x1, y1):
    return ft(x0, y0) + ft(x1, y1)

# Mullions (vertical frame posts) and the balcony slider, checked against his plan and photos
NORTH_MULLIONS = [4.6, 8.9, 18.3]        # x in feet; bedroom wall at 13.7 also splits the glass
EAST_MULLIONS = [3.7, 7.95, 16.9]        # y in feet; 12.25-16.85 is solid behind the entry closet
SLIDER = (18.3, 24.2)                    # x range, two panels, meets the TV wall

WINDOWS = [
    (0.0, -0.2, 24.2, -0.2),     # north glass, bedroom wall to the TV wall
    line(951, 566, 951, 1016),    # east glass
]

DOORS = [  # (hinge x, y, leaf length, label)
    ("front door", line(768, 992, 848, 992)),
    ("bedroom door", line(479, 655, 479, 740)),
    ("powder door", line(480, 741, 545, 741)),
    ("bath door", line(320, 910, 385, 910)),
    ("entry closet door", (23.85, 14.5, 23.85, 16.6)),
]

FIXTURES = {  # labelled boxes, not walls
    "fridge": rect(712, 828, 765, 878),
    "counter / sink / DW": rect(610, 828, 712, 878),
    "stove": rect(557, 765, 607, 830),
    "W/D": rect(485, 828, 544, 878),
    "toilet": rect(410, 815, 470, 875),
    "powder sink": rect(397, 745, 427, 775),
    "tub": rect(262, 1055, 411, 1113),
    "vanity": rect(262, 915, 315, 990),
    "closet": rect(255, 785, 310, 907),
    "wardrobe": (11.6, 0.6, 2.0, 6.45),         # window to the far wall, depth guessed (07-bedroom__..._9)
    "access panel": (23.7, 12.5, 0.15, 1.8),    # framed mech panel on the corridor side
}

ROOMS = [  # (label, sub-label, x, y) in feet; numbers match zones.md
    ("1 ENTRY NOOK", "", 23.6, 19.8),
    ("2 KITCHEN", "8'6\"", 16.5, 11.6),
    ("3 LIVING AREA", "", 18.6, 4.5),
    ("4 DINING", "", 24.4, 8.5),
    ("5 BEDROOM HALL", "", 13.2, 9.3),
    ("6 POWDER + W/D", "", 8.4, 11.9),
    ("7 BEDROOM", "~13'8\" wide", 4.4, 3.6),
    ("8 CLOSET", "hall", 3.85, 14.2),
    ("9 BATHROOM", "", 3.6, 20.5),
]

BALCONY = [ft(240, 385) + ft(1030, 462), ft(955, 462) + ft(1030, 1240)]


def svg():
    s = 30  # px per foot in the output
    pad = 2.5
    xs = [-1, 31.5]
    ys = [-4, 31]
    W = (xs[1] - xs[0] + 2 * pad) * s
    H = (ys[1] - ys[0] + 2 * pad) * s
    def X(v): return (v - xs[0] + pad) * s
    def Y(v): return (v - ys[0] + pad) * s
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" '
         f'viewBox="0 0 {W:.0f} {H:.0f}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="100%" height="100%" fill="white"/>']
    # 1 ft grid
    for gx in range(-1, 32):
        o.append(f'<line x1="{X(gx)}" y1="{Y(ys[0])}" x2="{X(gx)}" y2="{Y(ys[1])}" stroke="#eee"/>')
    for gy in range(-4, 32):
        o.append(f'<line x1="{X(xs[0])}" y1="{Y(gy)}" x2="{X(xs[1])}" y2="{Y(gy)}" stroke="#eee"/>')
    for x0, y0, x1, y1 in BALCONY:
        o.append(f'<rect x="{X(x0)}" y="{Y(y0)}" width="{(x1-x0)*s}" height="{(y1-y0)*s}" '
                 f'fill="#f4f4f4" stroke="#999" stroke-dasharray="6 4"/>')
    o.append(f'<text x="{X(12)}" y="{Y(-1.6)}" font-size="14" fill="#777">10 BALCONY</text>')
    o.append(f'<text x="{X(29.6)}" y="{Y(12)}" font-size="14" fill="#777" transform="rotate(90 {X(29.6)} {Y(12)})">10 BALCONY</text>')
    for name, (x, y, w, h) in FIXTURES.items():
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{w*s}" height="{h*s}" fill="none" stroke="#aaa"/>')
        o.append(f'<text x="{X(x+w/2)}" y="{Y(y+h/2)+4}" font-size="10" fill="#888" text-anchor="middle">{name}</text>')
    for x0, y0, x1, y1 in WINDOWS:
        o.append(f'<line x1="{X(x0)}" y1="{Y(y0)}" x2="{X(x1)}" y2="{Y(y1)}" stroke="#4a90d9" stroke-width="5"/>')
    for x, y, w, h in WALLS.values():
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{max(w,0.15)*s}" height="{max(h,0.15)*s}" fill="#222"/>')
    for pts in WALL_POLYS:
        o.append('<polygon points="' + " ".join(f"{X(x)},{Y(y)}" for x, y in pts) + '" fill="#222"/>')
    cx, cy, cw, ch = WALLS["coat closet"]
    o.append(f'<text x="{X(cx+cw/2)}" y="{Y(cy+ch/2)+4}" font-size="11" fill="white" text-anchor="middle">mech closet</text>')
    for x, y, w, h in REMOVED.values():
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{max(w,0.15)*s}" height="{max(h,0.15)*s}" '
                 f'fill="none" stroke="#d9534f" stroke-width="2" stroke-dasharray="5 4"/>')
    for _, (x0, y0, x1, y1) in DOORS:
        o.append(f'<line x1="{X(x0)}" y1="{Y(y0)}" x2="{X(x1)}" y2="{Y(y1)}" stroke="#e08a00" stroke-width="5"/>')
    for label, sub, x, y in ROOMS:
        o.append(f'<text x="{X(x)}" y="{Y(y)}" font-size="15" font-weight="bold" text-anchor="middle">{label}</text>')
        if sub:
            o.append(f'<text x="{X(x)}" y="{Y(y)+17}" font-size="12" fill="#555" text-anchor="middle">{sub}</text>')
    # overall dimensions
    o.append(f'<text x="{X(13.6)}" y="{Y(30.2)}" font-size="13" text-anchor="middle">'
             f'Inside width, window wall: {WIDTH_FT:.1f} ft</text>')
    # legend
    ly = Y(27.5)
    items = [("#222", "wall"), ("#d9534f", "removed walls (builder plan)"),
             ("#4a90d9", "window / glass"), ("#e08a00", "door")]
    for i, (c, t) in enumerate(items):
        lx = X(17) + (i // 2) * 210
        yy = ly + (i % 2) * 22
        o.append(f'<rect x="{lx}" y="{yy-10}" width="18" height="10" fill="{c}"/>')
        o.append(f'<text x="{lx+26}" y="{yy}" font-size="12">{t}</text>')
    o.append('</svg>')
    return "\n".join(o)


WIDTH_FT = (946 - OX) / PX_PER_FT

if __name__ == "__main__":
    with open("footprint.svg", "w") as f:
        f.write(svg())
    print("wrote footprint.svg")
