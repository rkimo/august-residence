"""Clean, builder-style redraw of his floor plan, using the geometry in footprint.py.
Run: python3 floorplan_clean.py  ->  writes 00-floorplan__his-unit-clean.svg
"""
import math
from footprint import WALLS, WALL_POLYS, WINDOWS, FIXTURES, BALCONY, SLIDER, NORTH_MULLIONS, EAST_MULLIONS

S = 32  # px per foot
X0, Y0 = -1.5, -5.0
W_FT, H_FT = 34.5, 35.0


def X(v): return (v - X0) * S
def Y(v): return (v - Y0) * S


# Door swings: hinge, closed end, open end (feet)
DOORS = [
    ((20.3, 20.57), (23.43, 20.57), (20.3, 17.44)),  # front door
    ((8.6, 10.5), (8.6, 7.25), (5.35, 10.5)),        # bedroom
    ((11.0, 10.7), (8.95, 10.7), (11.0, 12.75)),     # powder
    ((5.1, 17.2), (2.6, 17.2), (5.1, 19.7)),         # bath
    ((23.85, 14.5), (23.85, 16.6), (21.75, 14.5)),   # entry closet, handle on the front-door side
]

LABELS = [  # text, sub, x, y
    ("BEDROOM", "13'8\" x 7'2\" + 8'9\" x 12'2\"", 5.2, 4.2),
    ("LIVING", "", 18.6, 4.5),
    ("DINING", "", 24.4, 8.5),
    ("KITCHEN", "8'6\"", 16.5, 12.0),
    ("BATH", "", 3.7, 21.0),
    ("POWDER", "W/D", 8.4, 12.0),
    ("ENTRY", "", 24.6, 18.9),
    ("ENTRY", "CLOSET + mech", 25.6, 14.9),
]


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W_FT*S:.0f}" height="{H_FT*S:.0f}" '
         f'font-family="Helvetica, Arial, sans-serif">',
         '<rect width="100%" height="100%" fill="white"/>']
    # balcony outline
    for x0, y0, x1, y1 in BALCONY:
        o.append(f'<rect x="{X(x0)}" y="{Y(y0)}" width="{(x1-x0)*S}" height="{(y1-y0)*S}" '
                 f'fill="none" stroke="#555" stroke-width="1.5"/>')
    o.append(f'<text x="{X(13)}" y="{Y(-1.4)}" font-size="15" letter-spacing="2">BALCONY</text>')
    o.append(f'<text x="{X(29.5)}" y="{Y(10)}" font-size="15" letter-spacing="2" '
             f'transform="rotate(90 {X(29.5)} {Y(10)})">BALCONY</text>')
    # glass: thin double line
    for x0, y0, x1, y1 in WINDOWS:
        for d in (-0.12, 0.12):
            dx, dy = (0, d) if y0 == y1 else (d, 0)
            o.append(f'<line x1="{X(x0+dx)}" y1="{Y(y0+dy)}" x2="{X(x1+dx)}" y2="{Y(y1+dy)}" '
                     f'stroke="#222" stroke-width="1.2"/>')
    # fixtures
    for name, (x, y, w, h) in FIXTURES.items():
        dash = ' stroke-dasharray="6 4"' if name == "closet" else ''
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{w*S}" height="{h*S}" fill="none" '
                 f'stroke="#444" stroke-width="1"{dash}/>')
        short = {"counter / sink / DW": "SINK  DW", "fridge": "F", "stove": "RANGE",
                 "W/D": "W/D", "closet": "CL", "toilet": "WC", "tub": "TUB", "vanity": "VAN", "powder sink": "", "wardrobe": "CLOSET", "access panel": ""}.get(name, "")
        if short:
            o.append(f'<text x="{X(x+w/2)}" y="{Y(y+h/2)+4}" font-size="11" fill="#444" '
                     f'text-anchor="middle">{short}</text>')
    # walls
    for name, (x, y, w, h) in WALLS.items():
        if name == "coat closet":  # mechanical closet: outline, not solid
            o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{w*S}" height="{h*S}" fill="#ddd" '
                     f'stroke="#111" stroke-width="3"/>')
            continue
        o.append(f'<rect x="{X(x)}" y="{Y(y)}" width="{max(w,0.25)*S}" height="{max(h,0.25)*S}" fill="#111"/>')
    for pts in WALL_POLYS:
        o.append('<polygon points="' + " ".join(f"{X(x)},{Y(y)}" for x, y in pts) + '" fill="#111"/>')
    a, b = SLIDER
    o.append(f'<rect x="{X(a)}" y="{Y(-0.35)}" width="{(b-a)*S}" height="{0.3*S}" fill="white" stroke="#111" stroke-width="1.5"/>')
    o.append(f'<line x1="{X((a+b)/2)}" y1="{Y(-0.35)}" x2="{X((a+b)/2)}" y2="{Y(-0.05)}" stroke="#111" stroke-width="1.5"/>')
    o.append(f'<text x="{X((a+b)/2)}" y="{Y(-0.6)}" font-size="10" text-anchor="middle">SLIDER</text>')
    for m in NORTH_MULLIONS:
        o.append(f'<rect x="{X(m)-2}" y="{Y(-0.4)}" width="4" height="{0.4*S}" fill="#111"/>')
    for m in EAST_MULLIONS:
        o.append(f'<rect x="{X(27.25)}" y="{Y(m)-2}" width="{0.4*S}" height="4" fill="#111"/>')
    # doors
    for (hx, hy), (cx, cy), (ox, oy) in DOORS:
        r = math.hypot(cx - hx, cy - hy) * S
        o.append(f'<line x1="{X(hx)}" y1="{Y(hy)}" x2="{X(ox)}" y2="{Y(oy)}" stroke="#111" stroke-width="2"/>')
        a1 = math.atan2(oy - hy, ox - hx); a2 = math.atan2(cy - hy, cx - hx)
        sweep = 1 if ((a2 - a1) % (2 * math.pi)) < math.pi else 0
        o.append(f'<path d="M {X(ox)} {Y(oy)} A {r} {r} 0 0 {sweep} {X(cx)} {Y(cy)}" '
                 f'fill="none" stroke="#111" stroke-width="1" stroke-dasharray="4 3"/>')
    # labels
    for t, sub, x, y in LABELS:
        o.append(f'<text x="{X(x)}" y="{Y(y)}" font-size="16" font-weight="bold" text-anchor="middle" '
                 f'letter-spacing="1">{t}</text>')
        if sub:
            o.append(f'<text x="{X(x)}" y="{Y(y)+18}" font-size="12" fill="#333" text-anchor="middle">{sub}</text>')
    o.append(f'<text x="{X(0)}" y="{Y(28.6)}" font-size="13" fill="#333">'
             'His unit (W2H, modified). Redrawn from the listing plan; dimensions approximate.</text>')
    # scale bar: 5 ft
    o.append(f'<line x1="{X(0)}" y1="{Y(27.3)}" x2="{X(5)}" y2="{Y(27.3)}" stroke="#111" stroke-width="3"/>')
    o.append(f'<text x="{X(5.3)}" y="{Y(27.3)+4}" font-size="12">5 ft</text>')
    o.append('</svg>')
    with open("00-floorplan__his-unit-clean.svg", "w") as f:
        f.write("\n".join(o))
    print("wrote 00-floorplan__his-unit-clean.svg")


if __name__ == "__main__":
    main()
