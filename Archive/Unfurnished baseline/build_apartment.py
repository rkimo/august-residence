"""Builds August's apartment in Blender from footprint.py.

Run (from this folder):
  /Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python build_apartment.py
Writes apartment.blend and preview renders in renders/.

Plan coordinates are feet, origin at the inside top-left corner, y running away from the
north window. Blender gets metres, with y flipped so north is +Y. Heights are standard
Toronto condo guesses (edit HEIGHTS below once there are real measurements).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import bpy
import bmesh
from mathutils import Vector

from footprint import (WALLS, WALL_POLYS, FIXTURES, BALCONY, SLIDER,
                       NORTH_MULLIONS, EAST_MULLIONS)
from floorplan_clean import DOORS

FT = 0.3048

HEIGHTS = {
    "ceiling": 8.5,          # 8'6"
    "bulkhead": 7.5,         # 7'6" halls, baths, entry, kitchen cabinet soffit
    "bulkhead_high": 7.83,   # 7'10" dining nook / TV wall soffit
    "door": 6.67,            # 80" interior doors
    "front_door": 7.0,
    "counter": 3.0,
    "upper_bottom": 4.5,
    "glass_bottom": 0.25,
    "glass_top": 8.25,
    "railing": 3.5,
    "balcony_drop": 0.25,
}
H = HEIGHTS

# ----------------------------------------------------------------------------- helpers

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


COLS = {}

def col(name):
    if name not in COLS:
        c = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(c)
        COLS[name] = c
    return COLS[name]


MATS = {}

def mat(name, rgb, rough=0.6, metal=0.0, glass=False, alpha=1.0):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if glass:
        b.inputs["Transmission Weight"].default_value = 1.0
        b.inputs["Roughness"].default_value = 0.02
        b.inputs["IOR"].default_value = 1.45
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        if hasattr(m, "surface_render_method"):
            m.surface_render_method = "BLENDED"
        elif hasattr(m, "blend_method"):
            m.blend_method = "BLEND"
    m.diffuse_color = (*rgb, alpha)   # what the solid/workbench view shows
    MATS[name] = m
    return m


def setup_materials():
    mat("Wall", (0.92, 0.92, 0.90), 0.8)
    mat("Ceiling", (0.95, 0.95, 0.95), 0.9)
    mat("Laminate (dark)", (0.16, 0.14, 0.13), 0.45)
    mat("Tile", (0.85, 0.82, 0.76), 0.35)
    mat("Glass", (0.85, 0.95, 0.95), glass=True, alpha=0.25)
    mat("Frosted glass", (0.85, 0.9, 0.9), 0.5, alpha=0.6)
    mat("Railing glass", (0.6, 0.85, 0.8), glass=True, alpha=0.35)
    mat("Aluminum", (0.25, 0.26, 0.28), 0.4, 0.8)
    mat("Door (white)", (0.95, 0.95, 0.93), 0.5)
    mat("Front door", (0.38, 0.34, 0.31), 0.5)
    mat("Cabinet", (0.80, 0.77, 0.72), 0.5)
    mat("Countertop", (0.55, 0.53, 0.50), 0.3)
    mat("Stainless", (0.7, 0.7, 0.72), 0.25, 1.0)
    mat("Black", (0.03, 0.03, 0.03), 0.4)
    mat("Porcelain", (0.97, 0.97, 0.97), 0.15)
    mat("Concrete", (0.6, 0.58, 0.55), 0.9)
    mat("Chrome", (0.8, 0.8, 0.8), 0.1, 1.0)
    mat("Sprinkler", (0.75, 0.6, 0.3), 0.3, 1.0)
    mat("Grille", (0.97, 0.97, 0.97), 0.6)


def to_bl(x, y, z):
    return Vector((x * FT, -y * FT, z * FT))


def box(name, x, y, w, h, z0, z1, material, collection):
    """Axis-aligned box. x, y, w, h in plan feet (y down), z in feet."""
    if w < 0:
        x, w = x + w, -w
    if h < 0:
        y, h = y + h, -h
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    ob.location = to_bl(x + w / 2, y + h / 2, (z0 + z1) / 2)
    ob.scale = (w * FT, h * FT, (z1 - z0) * FT)
    me.materials.append(MATS[material])
    col(collection).objects.link(ob)
    return ob


def prism(name, pts, z0, z1, material, collection):
    """Extrude a plan polygon (feet) from z0 to z1."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    verts = [bm.verts.new(to_bl(x, y, z0)) for x, y in pts]
    face = bm.faces.new(verts)
    ext = bmesh.ops.extrude_face_region(bm, geom=[face])
    up = Vector((0, 0, (z1 - z0) * FT))
    bmesh.ops.translate(bm, vec=up, verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    me.materials.append(MATS[material])
    col(collection).objects.link(ob)
    return ob


def slab_between(name, p0, p1, thick, z0, z1, material, collection):
    """A thin slab along the plan segment p0->p1 (door leaves, headers)."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    ob = box(name, 0, 0, L, thick, z0, z1, material, collection)
    ang = math.atan2(-(y1 - y0), x1 - x0)          # blender y is flipped
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    ob.location = to_bl(mx, my, (z0 + z1) / 2)
    ob.rotation_euler = (0, 0, ang)
    return ob


def cyl(name, x, y, z0, z1, r, material, collection, verts=16):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r * FT, depth=(z1 - z0) * FT,
                                        location=to_bl(x, y, (z0 + z1) / 2))
    ob = bpy.context.active_object
    ob.name = name
    ob.data.materials.append(MATS[material])
    for c in ob.users_collection:
        c.objects.unlink(ob)
    col(collection).objects.link(ob)
    return ob

# ----------------------------------------------------------------------------- the unit

C = H["ceiling"]

# Floor areas (plan rects): main, bath wing, entry
FLOOR_RECTS = [(0, -0.2, 27.3, 16.2), (0, 16.0, 6.7, 10.0), (20.0, 16.0, 7.3, 5.7)]
TILE_RECTS = [(5.45, 10.75, 5.95, 5.25),    # powder
              (0, 17.3, 6.2, 8.65)]          # bath


def build_shell():
    for i, (x, y, w, h) in enumerate(FLOOR_RECTS):
        box(f"Floor {i+1}", x, y, w, h, -0.1, 0, "Laminate (dark)", "Shell")
        box(f"Ceiling {i+1}", x, y, w, h, C, C + 0.1, "Ceiling", "Shell")
    for i, (x, y, w, h) in enumerate(TILE_RECTS):
        box(f"Tile floor {i+1}", x, y, w, h, 0, 0.02, "Tile", "Shell")

    skip = {"coat closet"}
    for name, (x, y, w, h) in WALLS.items():
        if name in skip:
            continue
        box(f"Wall - {name}", x, y, max(w, 0.2), max(h, 0.2), 0, C, "Wall", "Shell")
    for i, pts in enumerate(WALL_POLYS):
        prism(f"Wall - entry jog {i+1}", pts, 0, C, "Wall", "Shell")

    # entry closet + mech shaft: a solid block (its door and panel are added on its face)
    x, y, w, h = WALLS["coat closet"]
    box("Entry closet + mech", x, y, w, h, 0, C, "Wall", "Closets")

    # headers above door openings
    for i, (hinge, closed, _open) in enumerate(DOORS):
        if closed[0] == hinge[0] and abs(closed[0] - 23.85) < 0.01:
            continue  # entry closet door is on a solid face, no opening
        top = H["front_door"] if i == 0 else H["door"]
        slab_between(f"Header {i+1}", hinge, closed, 0.4, top, C, "Wall", "Shell")


def build_bulkheads():
    b, bh = H["bulkhead"], H["bulkhead_high"]
    rects = [
        ("Bulkhead - kitchen back run", (11.9, 13.8, 8.2, 2.2), b),
        ("Bulkhead - kitchen return", (11.9, 10.6, 2.2, 3.2), b),
        ("Bulkhead - bedroom hall", (8.6, 7.25, 5.3, 3.4), b),
        ("Bulkhead - powder", (5.4, 10.7, 6.5, 5.3), b),
        ("Bulkhead - closet hall + bath", (0, 12.2, 6.7, 13.8), b),
        ("Bulkhead - corridor to front door", (20.1, 12.25, 3.8, 9.0), b),
        ("Bulkhead - entry nook", (23.9, 16.85, 3.4, 4.8), b),
        ("Bulkhead - over bedroom closet", (11.6, 0, 2.05, 7.05), b),
        ("Bulkhead - dining nook + TV wall", (24.0, -0.2, 3.3, 12.45), bh),
    ]
    for name, (x, y, w, h), z in rects:
        box(name, x, y, w, h, z, C, "Wall", "Bulkheads")


def build_windows():
    g0, g1 = H["glass_bottom"], H["glass_top"]
    # north wall: glass from the west wall to the TV wall, bedroom wall splits it
    edges = sorted(set([0.0, 13.64, 13.84, 24.2] + NORTH_MULLIONS))
    panes = [(0.0, 4.6), (4.6, 8.9), (8.9, 13.64), (13.84, SLIDER[0])]
    for i, (a, b) in enumerate(panes):
        box(f"Glass N{i+1}", a, -0.25, b - a, 0.05, g0, g1, "Glass", "Windows")
    for m in NORTH_MULLIONS:
        box(f"Mullion N {m}", m - 0.07, -0.4, 0.14, 0.35, 0, C, "Aluminum", "Windows")
    box("Window sill N", 0, -0.4, 24.2, 0.35, 0, g0, "Aluminum", "Windows")
    box("Window head N", 0, -0.4, 24.2, 0.35, g1, C, "Aluminum", "Windows")
    # balcony slider: fixed panel outside, sliding panel inside, meeting in the middle
    a, b = SLIDER
    mid = (a + b) / 2
    box("Slider - fixed panel", mid - 0.1, -0.33, b - mid + 0.1, 0.05, g0, g1, "Glass", "Windows")
    box("Slider - sliding panel", a, -0.2, mid - a + 0.1, 0.05, g0, g1, "Glass", "Windows")
    for x in (a, mid - 0.05, mid + 0.05, b - 0.12):
        box(f"Slider frame {x:.1f}", x, -0.4, 0.12, 0.35, 0, C, "Aluminum", "Windows")
    box("Slider handle", mid - 0.35, -0.12, 0.08, 0.06, 3.2, 4.0, "Aluminum", "Windows")

    # east wall: dining nook (2 panes) and entry nook (1 pane); solid behind the entry closet
    panes = [(3.7, 7.95), (7.95, 12.25), (16.85, 21.55)]
    for i, (a, b) in enumerate(panes):
        box(f"Glass E{i+1}", 27.3, a, 0.05, b - a, g0, g1, "Glass", "Windows")
        box(f"Window sill E{i+1}", 27.25, a, 0.35, b - a, 0, g0, "Aluminum", "Windows")
        box(f"Window head E{i+1}", 27.25, a, 0.35, b - a, g1, C, "Aluminum", "Windows")
    for m in EAST_MULLIONS + [12.25, 21.55]:
        box(f"Mullion E {m}", 27.25, m - 0.07, 0.35, 0.14, 0, C, "Aluminum", "Windows")


def build_doors():
    for i, (hinge, closed, opened) in enumerate(DOORS):
        name = ["Front door", "Bedroom door", "Powder door", "Bath door", "Entry closet door"][i]
        if name == "Entry closet door":
            # flush door on the block's corridor face, drawn closed
            x = 23.85
            box(name, x - 0.06, 14.5, 0.06, 2.1, 0, H["door"], "Door (white)", "Doors")
            box(name + " lever", x - 0.15, 16.2, 0.09, 0.3, 3.3, 3.4, "Chrome", "Doors")
            continue
        top = H["front_door"] if name == "Front door" else H["door"]
        material = "Front door" if name == "Front door" else "Door (white)"
        # leaf drawn open, as on the plan
        leaf = slab_between(name, hinge, opened, 0.15, 0, top, material, "Doors")
        ox, oy = opened
        hx, hy = hinge
        lx, ly = hx + (ox - hx) * 0.9, hy + (oy - hy) * 0.9
        cyl(name + " lever", lx, ly, 3.25, 3.4, 0.05, "Chrome", "Doors")

    # mech access panel + thermostat on the entry closet's corridor face
    box("Mech access panel", 23.75, 12.5, 0.1, 1.8, 1.0, 6.0, "Door (white)", "Doors")
    box("Thermostat", 23.8, 13.2, 0.05, 0.3, 5.0, 5.4, "Door (white)", "Doors")

    # closet hall: two sliding panels on the closet's open face
    x, y, w, h = FIXTURES["closet"]
    face = x + w
    box("Closet hall slider A", face - 0.1, y, 0.05, h / 2 + 0.1, 0, H["door"], "Door (white)", "Closets")
    box("Closet hall slider B", face - 0.03, y + h / 2 - 0.1, 0.05, h / 2 + 0.1, 0, H["door"], "Door (white)", "Closets")
    box("Closet hall closet header", x, y, w, h, H["door"], C, "Wall", "Closets")
    box("Closet hall rod", x + 0.9, y + 0.1, 0.05, h - 0.2, 5.6, 5.65, "Chrome", "Closets")


def build_bedroom_closet():
    x, y, w, h = FIXTURES["wardrobe"]
    top = H["bulkhead"]
    box("Bedroom closet body", x + 0.1, y, w - 0.1, h, 0, top, "Cabinet", "Closets")
    box("Bedroom closet slider A", x, y, 0.05, h / 2 + 0.1, 0.1, top - 0.1, "Door (white)", "Closets")
    box("Bedroom closet slider B", x + 0.06, y + h / 2 - 0.1, 0.05, h / 2 + 0.1, 0.1, top - 0.1, "Door (white)", "Closets")


def build_kitchen():
    ct, ub = H["counter"], H["upper_bottom"]
    top = H["bulkhead"]
    k = "Kitchen"
    # back run (against the core wall), east to west: fridge, sink, dishwasher, corner
    box("Base cabinets - back run", 14.0, 13.95, 4.0, 2.05, 0.33, ct - 0.12, "Cabinet", k)
    box("Toe kick - back run", 14.0, 14.1, 4.0, 1.9, 0, 0.33, "Black", k)
    box("Countertop - back run", 11.9, 13.9, 6.1, 2.1, ct - 0.12, ct, "Countertop", k)
    box("Dishwasher", 14.8, 13.95, 1.5, 2.0, 0.05, ct - 0.12, "Stainless", k)
    box("Sink", 16.5, 14.3, 1.3, 1.3, ct - 0.7, ct - 0.11, "Stainless", k)
    cyl("Faucet", 17.15, 15.75, ct, ct + 1.1, 0.04, "Chrome", k)
    box("Fridge", 18.0, 13.75, 2.05, 2.25, 0, 5.6, "Stainless", k)
    # return along the powder wall: drawers, range, blind corner
    box("Base cabinets - return", 11.9, 10.6, 2.05, 3.35, 0.33, ct - 0.12, "Cabinet", k)
    box("Countertop - return", 11.9, 10.6, 2.1, 3.3, ct - 0.12, ct, "Countertop", k)
    box("Range", 11.9, 11.8, 2.1, 2.5, 0, ct + 0.05, "Stainless", k)
    box("Range cooktop", 12.0, 11.9, 1.9, 2.3, ct + 0.05, ct + 0.08, "Black", k)
    box("Microwave (over range)", 11.9, 11.8, 1.4, 2.5, 5.0, 6.4, "Stainless", k)
    # uppers up to the soffit
    box("Upper cabinets - back run", 11.9, 14.75, 6.1, 1.25, ub, top, "Cabinet", k)
    box("Upper cabinet - over fridge", 18.0, 14.0, 2.05, 2.0, 6.0, top, "Cabinet", k)
    box("Upper cabinets - return (north)", 11.9, 10.6, 1.25, 1.2, ub, top, "Cabinet", k)
    box("Upper cabinet - over microwave", 11.9, 11.8, 1.25, 2.5, 6.4, top, "Cabinet", k)
    # track light on the kitchen ceiling
    box("Track light rail", 14.5, 12.5, 3.2, 0.12, C - 0.08, C, "Chrome", k)
    for i in range(4):
        cyl(f"Track head {i+1}", 14.8 + i * 0.85, 12.56, C - 0.6, C - 0.1, 0.12, "Chrome", k)


def build_baths():
    b = "Bath"
    # main bath (behind the bedroom closet hall)
    x, y, w, h = FIXTURES["tub"]
    box("Tub", x, y, w, h, 0, 1.6, "Porcelain", b)
    box("Tub surround tile", 0.0, y, 6.17, 0.05, 1.6, 7.0, "Tile", b)
    box("Shower curtain rod", x, y - 0.05, w, 0.05, 6.6, 6.65, "Chrome", b)
    x, y, w, h = FIXTURES["vanity"]
    box("Vanity", x, y, w, h, 0.3, 2.75, "Cabinet", b)
    box("Vanity top", x, y, w + 0.05, h, 2.75, 2.85, "Countertop", b)
    box("Bath mirror", 0.02, y + 0.3, 0.05, h - 0.6, 3.5, 6.0, "Chrome", b)
    box("Bath toilet tank", 0.0, 20.6, 0.7, 1.7, 1.4, 2.6, "Porcelain", b)
    box("Bath toilet bowl", 0.5, 20.8, 1.9, 1.3, 0, 1.4, "Porcelain", b)
    # powder room
    x, y, w, h = FIXTURES["toilet"]
    box("Powder toilet tank", x + 0.3, y + h - 0.7, w - 0.6, 0.7, 1.4, 2.6, "Porcelain", b)
    box("Powder toilet bowl", x + 0.5, y + 0.2, w - 1.0, h - 0.8, 0, 1.4, "Porcelain", b)
    x, y, w, h = FIXTURES["powder sink"]
    box("Powder sink (wall hung)", x, y, w, h, 2.5, 2.9, "Porcelain", b)
    box("Powder mirror", 5.5, y + 0.1, 0.05, h - 0.2, 3.6, 5.6, "Chrome", b)
    x, y, w, h = FIXTURES["W/D"]
    box("Stacked washer/dryer", x + 0.1, y + 0.1, w - 0.2, h - 0.1, 0, 6.2, "Porcelain", b)


def build_ceiling_details():
    c = "Ceiling details"
    b, bh = H["bulkhead"], H["bulkhead_high"]
    sprinklers = [  # x, y, ceiling height there
        (6.5, 3.5, C), (3.0, 9.5, C), (18.5, 5.5, C), (25.6, 8.0, bh), (16.5, 12.2, C),
        (11.0, 8.9, b), (3.6, 14.5, b), (3.2, 21.0, b), (8.6, 12.8, b), (25.5, 19.0, b),
        (22.0, 14.5, b),
    ]
    for i, (x, y, z) in enumerate(sprinklers):
        cyl(f"Sprinkler {i+1} escutcheon", x, y, z - 0.02, z, 0.13, "Chrome", c)
        cyl(f"Sprinkler {i+1} head", x, y, z - 0.2, z - 0.02, 0.04, "Sprinkler", c)
    smoke = [(5.0, 5.0, C), (12.6, 9.2, b), (20.0, 7.5, C)]
    for i, (x, y, z) in enumerate(smoke):
        cyl(f"Smoke/CO detector {i+1}", x, y, z - 0.15, z, 0.25, "Porcelain", c, 24)
    # HVAC grilles on bulkhead faces / high walls (as seen in the photos)
    box("HVAC grille - bedroom (over closet)", 11.55, 3.0, 0.05, 1.6, 7.6, 8.2, "Grille", c)
    box("HVAC grille - living (TV wall soffit)", 23.95, 2.5, 0.05, 1.4, 7.95, 8.4, "Grille", c)
    box("HVAC grille - dining (closet face)", 25.0, 12.2, 1.2, 0.05, 6.8, 7.3, "Grille", c)
    box("HVAC grille - corridor", 20.15, 17.0, 0.05, 1.0, 6.9, 7.35, "Grille", c)
    box("Bath exhaust", 3.0, 22.0, 0.7, 0.7, b - 0.03, b, "Grille", c)
    box("Powder exhaust", 9.5, 12.0, 0.7, 0.7, b - 0.03, b, "Grille", c)
    # ceiling light boxes
    for i, (x, y, z) in enumerate([(6.5, 5.0, C), (4.0, 15.5, b), (3.5, 19.0, b), (22.0, 19.0, b)]):
        cyl(f"Ceiling light {i+1}", x, y, z - 0.25, z, 0.4, "Porcelain", c, 24)


def build_balcony():
    bc = "Balcony"
    z = -H["balcony_drop"]
    for i, (x0, y0, x1, y1) in enumerate(BALCONY):
        box(f"Balcony slab {i+1}", x0, y0, x1 - x0, y1 - y0, z - 0.6, z, "Concrete", bc)
        box(f"Balcony ceiling {i+1}", x0, y0, x1 - x0, y1 - y0, C + 0.6, C + 1.2, "Concrete", bc)
    (nx0, ny0, nx1, ny1), (ex0, ey0, ex1, ey1) = BALCONY
    r = H["railing"]
    # north run along the outer edge, east run along the outer edge
    box("Railing glass N", nx0, ny0, nx1 - nx0, 0.05, z + 0.3, z + r - 0.1, "Railing glass", bc)
    box("Railing top N", nx0, ny0 - 0.05, nx1 - nx0, 0.15, z + r - 0.1, z + r, "Aluminum", bc)
    box("Railing glass E", ex1 - 0.05, ey0, 0.05, ey1 - ey0, z + 0.3, z + r - 0.1, "Railing glass", bc)
    box("Railing top E", ex1 - 0.1, ey0, 0.15, ey1 - ey0, z + r - 0.1, z + r, "Aluminum", bc)
    x = nx0
    while x < nx1:
        box(f"Railing post N {x:.0f}", x, ny0, 0.12, 0.12, z, z + r, "Aluminum", bc)
        x += 4.0
    y = ey0
    while y < ey1:
        box(f"Railing post E {y:.0f}", ex1 - 0.12, y, 0.12, 0.12, z, z + r, "Aluminum", bc)
        y += 4.0
    # frosted privacy screens at the ends (neighbours)
    box("Privacy screen W", nx0, ny0, 0.08, ny1 - ny0 + 0.2, z, C, "Frosted glass", bc)
    box("Privacy screen S", ex0, ey1 - 0.08, ex1 - ex0, 0.08, z, C, "Frosted glass", bc)

# ----------------------------------------------------------------------------- scene

def setup_scene():
    sc = bpy.context.scene
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.0
    so = bpy.data.objects.new("Sun", sun)
    so.rotation_euler = (math.radians(50), 0, math.radians(30))
    col("Lights + cameras").objects.link(so)
    for i, (x, y) in enumerate([(6, 6), (19, 6), (16, 12), (24, 18), (3, 20)]):
        L = bpy.data.lights.new(f"Room light {i+1}", "AREA")
        L.energy = 150
        L.size = 1.5
        lo = bpy.data.objects.new(f"Room light {i+1}", L)
        lo.location = to_bl(x, y, C - 0.6)
        col("Lights + cameras").objects.link(lo)
    world = bpy.data.worlds.new("World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.8, 0.85, 0.9, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
    sc.world = world
    sc.unit_settings.system = "IMPERIAL"
    sc.unit_settings.length_unit = "FEET"


def camera(name, loc, target, lens=18, ortho=None):
    cam = bpy.data.cameras.new(name)
    cam.lens = lens
    if ortho:
        cam.type = "ORTHO"
        cam.ortho_scale = ortho
    ob = bpy.data.objects.new(name, cam)
    ob.location = loc
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    col("Lights + cameras").objects.link(ob)
    return ob


def render_previews():
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light = "STUDIO"
    sh.color_type = "MATERIAL"
    sh.show_shadows = True
    sh.show_cavity = True
    sh.show_xray = False
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1100
    os.makedirs(os.path.join(HERE, "renders"), exist_ok=True)

    # hide ceilings / balcony ceiling for the top view
    tops = [o for o in bpy.data.objects if o.name.startswith(("Ceiling", "Balcony ceiling", "Bulkhead",
                                                               "Sprinkler", "Smoke", "Track", "Header"))
            or o.users_collection[0].name == "Ceiling details"]
    views = [
        ("top", camera("Cam top", to_bl(14, 11, 60), to_bl(14, 11, 0), ortho=11.5), True),
        ("living_to_kitchen", camera("Cam living", to_bl(17, 1.2, 5.2), to_bl(20, 16, 3.5)), False),
        ("kitchen", camera("Cam kitchen", to_bl(16.5, 7.5, 5.2), to_bl(15.5, 16, 3.5)), False),
        ("dining_nook", camera("Cam dining", to_bl(18.5, 9.5, 5.0), to_bl(27.3, 7.5, 4.5)), False),
        ("to_front_door", camera("Cam entry", to_bl(25.0, 6.0, 5.2), to_bl(21.5, 21.0, 3.5)), False),
        ("bedroom", camera("Cam bedroom", to_bl(1.0, 6.5, 5.2), to_bl(13.6, 2.5, 4.0)), False),
        ("closet_hall", camera("Cam closet hall", to_bl(4.0, 9.0, 5.2), to_bl(3.5, 24, 3.0)), False),
    ]
    for name, cam, hide_tops in views:
        for o in tops:
            o.hide_render = hide_tops
        sc.camera = cam
        sc.render.filepath = os.path.join(HERE, "renders", f"{name}.png")
        bpy.ops.render.render(write_still=True)
    for o in tops:
        o.hide_render = False


def main():
    reset()
    setup_materials()
    build_shell()
    build_bulkheads()
    build_windows()
    build_doors()
    build_bedroom_closet()
    build_kitchen()
    build_baths()
    build_ceiling_details()
    build_balcony()
    setup_scene()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "apartment.blend"))
    if "--no-renders" not in sys.argv:
        render_previews()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "apartment.blend"))
    print("BUILD OK")


main()
