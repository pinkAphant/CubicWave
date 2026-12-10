"""Shenmue PS2-style machiya_charcoal double casement window seated at z=0: charred yakisugi cedar (#262528) and warm shoji paper (#f2ead8) real double casement window unit with shuttered side panels and stone sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WOOD = ("walnut", "#262528")
PAPER = ("light", "#f2ead8")
STONE = ("concrete", "#787a74")
METAL = ("brushed_steel", "#484d54")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("stone_sill", 300, 1250, 60), *STONE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_l", 120, 90, 1240), *WOOD), x=0, y=-575, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r", 120, 90, 1240), *WOOD), x=0, y=575, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 120, 1240, 90), *WOOD), x=0, z=1210))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bot", 120, 1060, 90), *WOOD), x=0, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("shoji_paper", 24, 1060, 1060), *PAPER), x=0, z=150))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_v", 30, 36, 1060), *WOOD), x=0, z=150))
    parts.append(s3d.at(s3d.material(s3d.box("muntin_h", 30, 1060, 36), *WOOD), x=0, z=660))
    parts.append(s3d.at(s3d.material(s3d.box("shutter_l", 40, 280, 1140), *WOOD), x=40, y=-425, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("shutter_r", 40, 280, 1140), *WOOD), x=40, y=425, z=60))
    return s3d.assembly("shenmue_machiya_double_casement_window", *parts)
