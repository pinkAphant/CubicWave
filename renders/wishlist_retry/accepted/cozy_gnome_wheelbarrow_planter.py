"""Rustic wooden mini wheelbarrow planter overflowing with marigolds (460x240x310 mm)."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
SOIL = ("soil", "#3B281A")
LEAF = ("leaf", "#248A3E")
ORANGE = ("glossy_plastic", "#FF924C")
GOLD = ("glossy_plastic", "#FFCA3A")
STEEL = ("steel", "#34383E")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Pneumatic wheel at front (+X)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire", 140, 44), *RUBBER), x=180, y=-22, z=70, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 56, 52), *STEEL), x=180, y=-26, z=70, rx=90))
    # Twin oak side walls + floor + front nose
    parts.append(s3d.at(s3d.material(s3d.box("barrow_floor", 340, 180, 18), *OAK), x=-10, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("barrow_side_l", 340, 18, 110), *OAK), x=-10, y=-90, z=114))
    parts.append(s3d.at(s3d.material(s3d.box("barrow_side_r", 340, 18, 110), *OAK), x=-10, y=90, z=114))
    parts.append(s3d.at(s3d.material(s3d.box("barrow_front", 18, 180, 110), *OAK), x=160, z=114))
    parts.append(s3d.at(s3d.material(s3d.box("barrow_back", 18, 180, 110), *OAK), x=-180, z=114))
    # Twin handles + rear legs seated squarely at z=0
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 160, 24, 24), *OAK), x=-230, y=-76, z=186))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 160, 24, 24), *OAK), x=-230, y=76, z=186))
    parts.append(s3d.at(s3d.material(s3d.box("leg_l", 24, 24, 186), *STEEL), x=-150, y=-76, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_r", 24, 24, 186), *STEEL), x=-150, y=76, z=0))
    # Soil bed + leafy marigold foliage + bright blooms
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 320, 160, 48), *SOIL), x=-10, z=114))
    with s3d.facets(6):
        for i, (mx, my, mat) in enumerate(((-90, -30, ORANGE), (-30, 30, GOLD), (30, -30, ORANGE), (90, 20, GOLD), (0, 0, ORANGE))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 56), *mat), x=mx, y=my, z=162))
    return s3d.assembly("cozy_gnome_wheelbarrow_planter", *parts)
