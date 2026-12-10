"""Shenmue PS2-style shophouse_brick bay window unit seated at z=0: terracotta brick (#9c4a35) and varnished oak (#5e3a20) real projecting wooden bay window with sill planter box, mullions, and tiled mini-roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRICK = ("ceramic", "#9C4A35")
OAK = ("oak", "#5E3A20")
GLASS = ("glass", "#9FD4E8")
TERRA = ("ceramic", "#B85A3E")
LEAF = ("leaf", "#3E7A3A")

W, D, H = 1400, 500, 1400


def build():
    parts = []
    # brick apron wall with a real window opening
    apron = s3d.box("brick_apron_wall", W, 200, H)
    opening = s3d.at(s3d.box("window_opening", 1000, 400, 800), z=400)
    parts.append(s3d.material(s3d.cut(apron, opening), *BRICK))
    # projecting oak bay box with glazed front and sides
    bay = s3d.at(s3d.box("bay_box", 1100, 300, 800), y=-250, z=400)
    bay_cav = s3d.at(s3d.box("bay_cavity", 1000, 300, 700), y=-290, z=450)
    parts.append(s3d.material(s3d.cut(bay, bay_cav), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("bay_glass", 1000, 20, 700), y=-390, z=450), *GLASS))
    # oak mullions
    for mx in (-300, 0, 300):
        parts.append(s3d.material(s3d.at(s3d.box(f"mullion_{mx}", 40, 40, 800), x=mx, y=-390, z=400), *OAK))
    # sill planter box with soil and leafy sprouts
    planter = s3d.at(s3d.box("sill_planter", 900, 160, 160), y=-330, z=240)
    planter_cav = s3d.at(s3d.box("planter_cavity", 820, 120, 120), y=-330, z=280)
    parts.append(s3d.material(s3d.cut(planter, planter_cav), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("planter_soil", 820, 120, 60), y=-330, z=280), *LEAF))
    with s3d.facets(8):
        for i, sx in enumerate((-300, -100, 100, 300)):
            parts.append(s3d.material(s3d.at(s3d.sphere(f"sprout_{i}", 90), x=sx, y=-330, z=340), *LEAF))
    # tiled mini-roof over the bay
    roof = s3d.at(s3d.box("bay_mini_roof", 1200, 360, 60), y=-260, z=1200)
    parts.append(s3d.material(roof, *TERRA))
    return s3d.assembly("shenmue_shop_bay_window_unit", *parts)
