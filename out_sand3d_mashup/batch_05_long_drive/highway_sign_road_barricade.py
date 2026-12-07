"""Weathered timber road-closed sawhorse barricade with orange hazard planks and amber light (1420x740x1180 mm)."""
import sand3d as s3d

PINE = ("pine", "#8C6E4B")
ORG = ("painted_metal", "#D45A22")
WHT = ("painted_metal", "#DCD8CE")
AMBER = ("light", "#FFAA22")


def build():
    parts = []
    # Pair of A-frame sawhorse legs
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 58, 58, 1080), *PINE), x=sx, y=-180, z=0, rx=16))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 58, 58, 1080), *PINE), x=sx, y=180, z=0, rx=-16))
    # Upper & lower hazard striped barricade rails
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", 1420, 36, 220), *ORG), y=-120, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("rail_bot", 1420, 36, 160), *WHT), y=-145, z=480))
    for bx in (-420, 0, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{bx}", 165, 42, 215), *WHT), x=bx, y=-120, z=782))
    # Flashing amber battery beacon on top
    parts.append(s3d.at(s3d.material(s3d.box("beacon_box", 110, 95, 110), *ORG), x=420, y=-100, z=1000))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_lens", 95, 85), *AMBER), x=420, y=-100, z=1100))
    asm = s3d.assembly("highway_sign_road_barricade", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
