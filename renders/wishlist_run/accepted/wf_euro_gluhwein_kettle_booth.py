"""Wooden Christmas market gluhwein mulled-wine stall with copper cauldrons."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
PINE = ("pine", "#8C5E38")
COPPER = ("copper", "#C46D3B")
SNOW = ("snow", "#F4F8FC")
CERAMIC = ("ceramic", "#E8E2D4")
RED = ("painted_metal", "#B82828")

WIDTH = 1500
DEPTH = 880
HEIGHT = 2350


def build():
    parts = []
    # Four corner oak timber posts seated at z=0
    for px in (-690, 690):
        for py in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 80, 80, 2080), *OAK), x=px, y=py, z=0))

    # Front counter apron + top counter slab
    parts.append(s3d.at(s3d.material(s3d.box("counter_apron", 1380, 40, 880), *OAK), y=-380, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH, 420, 50), *PINE), y=-260, z=880))

    # Side half-walls
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 40, 680, 920), *OAK), x=-690, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 40, 680, 920), *OAK), x=690, z=0))

    # Pitched chalet roof + snow dusting
    roof_l = s3d.at(s3d.material(s3d.box("roof_slope_l", 820, DEPTH, 40), *OAK), x=-370, z=2120, ry=24)
    roof_r = s3d.at(s3d.material(s3d.box("roof_slope_r", 820, DEPTH, 40), *OAK), x=370, z=2120, ry=-24)
    snow_ridge = s3d.at(s3d.material(s3d.box("snow_ridge", 220, DEPTH - 20, 36), *SNOW), z=2314)
    parts.extend([roof_l, roof_r, snow_ridge])

    # Copper gluhwein cauldrons on counter
    with s3d.facets(8):
        for cx in (-320, 0, 320):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cauldron_{cx}", 220, 180), *COPPER), x=cx, y=-240, z=930))

    # Ceramic boot mugs on counter
    for mx in (-180, 160):
        parts.append(s3d.at(s3d.material(s3d.box(f"boot_mug_{mx}", 70, 70, 110), *CERAMIC), x=mx, y=-340, z=930))

    return s3d.assembly("wf_euro_gluhwein_kettle_booth", *parts)
