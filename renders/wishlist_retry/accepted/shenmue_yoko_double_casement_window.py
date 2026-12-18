"""Shenmue PS2-style yokosuka_plaster double casement window seated at z=0: warm cream plaster (#e6dcc8) and dark hinoki (#4a3222) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
GLASS = ("glass", "#9ED0EC")
STONE = ("concrete", "#7A7C80")

W, D, H = 1250, 240, 1300


def build():
    parts = []
    # Stone sill at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", W, D, 60), *STONE), z=0))
    # Left & right plaster piers
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"plaster_pier_{sx}", 220, D - 20, H - 60), *PLASTER), x=sx * (W // 2 - 110), z=60))
    # Top plaster lintel
    parts.append(s3d.at(s3d.material(s3d.box("plaster_lintel", W - 440, D - 20, 220), *PLASTER), z=H - 220))

    # Dark hinoki window frame & mullion
    parts.append(s3d.at(s3d.material(s3d.box("frame_bottom", 810, 120, 50), *HINOKI), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 810, 120, 50), *HINOKI), z=H - 270))
    parts.append(s3d.at(s3d.material(s3d.box("frame_mullion", 50, 110, H - 380), *HINOKI), z=110))

    # Twin casement glass panes
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"casement_glass_{sx}", 360, 16, H - 390), *GLASS), x=sx * 205, z=115))

    # Projecting wooden side shutters
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"shutter_panel_{sx}", 180, 30, H - 320), *HINOKI), x=sx * 305, y=-75, z=90))

    return s3d.assembly("shenmue_yoko_double_casement_window", *parts)
