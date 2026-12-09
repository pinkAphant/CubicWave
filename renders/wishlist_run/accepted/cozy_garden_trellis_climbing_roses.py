"""Cedar planter box with lattice trellis covered in climbing red roses."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
PINE = ("pine", "#B58352")
LEAF = ("leaf", "#1F6B38")
ROSE = ("velvet", "#D42626")

W, D, H = 780, 340, 1680


def build():
    parts = []
    # Oak trough planter (780 x 340 x 420)
    bot = s3d.at(s3d.material(s3d.box("planter_bottom", 780, 340, 36), *OAK), z=0)
    front = s3d.at(s3d.material(s3d.box("planter_front", 780, 36, 384), *OAK), y=-152, z=36)
    back = s3d.at(s3d.material(s3d.box("planter_back", 780, 36, 384), *OAK), y=152, z=36)
    left = s3d.at(s3d.material(s3d.box("planter_left", 36, 268, 384), *OAK), x=-372, z=36)
    right = s3d.at(s3d.material(s3d.box("planter_right", 36, 268, 384), *OAK), x=372, z=36)
    soil = s3d.at(s3d.material(s3d.box("soil_bed", 708, 268, 320), *LEAF), z=36)
    parts.extend([bot, front, back, left, right, soil])

    # Pine diamond lattice trellis (z=420..1680)
    for sx in (-360, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 44, 44, 1260), *PINE), x=sx, y=20, z=420))
    for rz in (620, 920, 1220, 1520):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{rz}", 720, 24, 28), *PINE), y=20, z=rz))
    for cx in (-240, -80, 80, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{cx}", 24, 24, 1180), *PINE), x=cx, y=20, z=460))

    # Climbing leafy vines and velvet rose blooms
    with s3d.facets(6):
        for i, (vx, vz) in enumerate(((-220, 520), (180, 780), (-140, 1080), (200, 1340))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"vine_{i}", 140), *LEAF), x=vx, y=-20, z=vz))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"rose_{i}", 86), *ROSE), x=vx + 40, y=-60, z=vz + 60))

    return s3d.assembly("cozy_garden_trellis_climbing_roses", *parts)
