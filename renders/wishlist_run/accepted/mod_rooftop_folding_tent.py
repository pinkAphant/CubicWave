"""Overland rooftop folding tent with pitched canvas A-frame and telescoping ladder."""
import sand3d as s3d

ALU = ("aluminium", "#32363C")
CANVAS = ("fabric", "#5D6648")
FLY = ("fabric", "#465038")
LADDER = ("aluminium", "#C4CCD2")

W, D, H = 1420, 2140, 1180


def build():
    parts = []
    # Base platform at z=0..120
    base = s3d.at(s3d.material(s3d.box("tent_base_platform", W, D, 120), *ALU), z=0)
    parts.append(base)

    # Pitched canvas A-frame tent (z=120..1180)
    with s3d.facets(10):
        # Left and right sloped canvas walls
        wall_l = s3d.at(s3d.material(s3d.box("canvas_wall_left", 40, D - 80, 1080), *CANVAS), x=-660, z=120, ry=-22)
        wall_r = s3d.at(s3d.material(s3d.box("canvas_wall_right", 40, D - 80, 1080), *CANVAS), x=660, z=120, ry=22)
        # Front and rear triangular gable walls
        gable_f = s3d.at(s3d.material(s3d.wedge("gable_front", 1320, 40, 1060, top=0), *CANVAS), y=-1030, z=120)
        gable_b = s3d.at(s3d.material(s3d.wedge("gable_rear", 1320, 40, 1060, top=0), *CANVAS), y=1030, z=120)
        # Overhanging rainfly roof ridge
        fly = s3d.at(s3d.material(s3d.wedge("rainfly_roof", 1420, D, 140, top=220), *FLY), z=1040)
        parts.extend([wall_l, wall_r, gable_f, gable_b, fly])

    # Telescoping aluminium ladder on front (-Y)
    for lx in (-220, 220):
        rail = s3d.at(s3d.material(s3d.box(f"ladder_rail_{lx}", 36, 36, 1060), *LADDER), x=lx, y=-1052, z=0)
        parts.append(rail)
    for rz in (240, 520, 800):
        rung = s3d.at(s3d.material(s3d.box(f"ladder_rung_{rz}", 440, 28, 28), *LADDER), y=-1052, z=rz)
        parts.append(rung)

    return s3d.assembly("mod_rooftop_folding_tent", *parts)
