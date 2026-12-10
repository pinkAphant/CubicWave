"""Shenmue PS2-style yokosuka_plaster double casement window seated at z=0: warm cream plaster (#e6dcc8) and dark hinoki (#4a3222) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
GLASS = ("glass", "#9ED0EC")
STONE = ("concrete", "#8A8580")

W, D, H = 1300, 300, 1250


def build():
    parts = []
    # Stone sill at z=0
    parts.append(s3d.material(s3d.at(s3d.box("stone_sill", W, D, 60), z=0), *STONE))
    # Left & right plaster piers
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"plaster_pier_{sx}", 220, D, H - 60), x=sx * (W // 2 - 110), z=60), *PLASTER))
    # Top plaster lintel
    parts.append(s3d.material(s3d.at(s3d.box("plaster_lintel", W - 440, D, 180), z=H - 180), *PLASTER))

    # Dark hinoki window frame
    fw = W - 440
    fh = H - 240
    parts.append(s3d.material(s3d.at(s3d.box("frame_bottom", fw, 120, 60), z=60), *HINOKI))
    parts.append(s3d.material(s3d.at(s3d.box("frame_top", fw, 120, 60), z=H - 180), *HINOKI))
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"frame_side_{sx}", 60, 120, fh - 120), x=sx * (fw // 2 - 30), z=120), *HINOKI))

    # Twin casement glass panes with muntin bars
    pane_w = fw // 2 - 60
    for sx in (-1, 1):
        cx = sx * (pane_w // 2 + 30)
        parts.append(s3d.material(s3d.at(s3d.box(f"glass_pane_{sx}", pane_w - 40, 16, fh - 180), x=cx, z=150), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.box(f"muntin_v_{sx}", 36, 40, fh - 180), x=cx, z=150), *HINOKI))
        parts.append(s3d.material(s3d.at(s3d.box(f"muntin_h_{sx}", pane_w - 40, 40, 36), x=cx, z=620), *HINOKI))

    return s3d.assembly("shenmue_yoko_double_casement_window", *parts)
