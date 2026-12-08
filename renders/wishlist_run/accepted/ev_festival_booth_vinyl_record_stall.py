"""Stylized low-poly festival vinyl record stall with flip bins and striped canopy."""
import sand3d as s3d

BIRCH = ("birch", "#CFA468")
DARK_WOOD = ("walnut", "#5A3820")
FABRIC_DARK = ("fabric", "#282C32")
FABRIC_RED = ("fabric", "#C9342C")
FABRIC_CREAM = ("fabric", "#F2EAD8")
VINYL = ("plastic", "#181A1E")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Four corner birch posts (2000 x 1200 x 2250)
    for px in (-960, 960):
        for py in (-560, 560):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 60, 60, 2080), *BIRCH), x=px, y=py, z=0))

    # Front counter & side display bins
    parts.append(s3d.at(s3d.material(s3d.box("front_counter", 1920, 360, 60), *BIRCH), y=-420, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 1920, 30, 880), *DARK_WOOD), y=-585, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_shelf", 1920, 240, 40), *BIRCH), y=480, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("back_shelf_2", 1920, 240, 40), *BIRCH), y=480, z=1520))

    # Tiered vinyl record flip bins on counter
    with s3d.facets(8):
        for bx in (-620, -220, 180, 580):
            parts.append(s3d.at(s3d.material(s3d.box(f"flip_bin_{bx}", 320, 260, 140), *DARK_WOOD), x=bx, y=-420, z=940))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vinyl_stack_{bx}", 220, 40), *VINYL), x=bx, y=-420, z=1080))

    # Striped fabric shade canopy (z=2080..2250)
    for i in range(6):
        sx = -800 + i * 320
        mat = FABRIC_RED if i % 2 == 0 else FABRIC_CREAM
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_stripe_{i}", 320, 1200, 30), *mat), x=sx, z=2220))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_valance", 2000, 24, 140), *FABRIC_DARK), y=-600, z=2080))

    return s3d.assembly("ev_festival_booth_vinyl_record_stall", *parts)
