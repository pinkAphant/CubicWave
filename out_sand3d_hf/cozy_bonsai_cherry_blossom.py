"""Flowering sakura cherry-blossom bonsai in an oval cream ceramic pot (340x260x360 mm)."""
import sand3d as s3d

POT_CREAM = ("ceramic", "#F4EFE4")
SOIL = ("soil", "#3E2E22")
TRUNK_BARK = ("bark", "#4A2E1B")
BLOSSOM_LT = ("leaf", "#FF9EB5")
BLOSSOM_DK = ("leaf", "#F279A6")


def build():
    parts = []
    # Four corner ceramic pot feet
    for sx in (-105, 105):
        for sy in (-75, 75):
            parts.append(s3d.at(s3d.material(s3d.box(f"pot_foot_{sx}_{sy}", 34, 28, 16), *POT_CREAM), x=sx, y=sy, z=0))
    # Hollowed oval-chamfered ceramic pot with soil bed
    pot_outer = s3d.at(s3d.chamfer(s3d.material(s3d.box("bonsai_pot", 340, 260, 74), *POT_CREAM), 22), z=16)
    pot_cut = s3d.at(s3d.box("pot_cavity", 300, 220, 62), z=34)
    parts.append(s3d.cut(pot_outer, pot_cut))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 294, 214, 46), *SOIL), z=30))

    # Gnarled branching sakura trunk & limbs
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_base", 52, 115, d2=34), *TRUNK_BARK), x=-20, z=70, ry=14))
        parts.append(s3d.at(s3d.material(s3d.cone("trunk_mid", 34, 105, d2=22), *TRUNK_BARK), x=8, z=165, ry=-18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_left", 20, 105), *TRUNK_BARK), x=-18, y=-12, z=190, ry=-52))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_right", 18, 115), *TRUNK_BARK), x=14, y=14, z=175, ry=56))
        parts.append(s3d.at(s3d.material(s3d.cylinder("branch_top", 18, 85), *TRUNK_BARK), x=-12, z=245, ry=10))

        # Tiered pink cherry-blossom cloud clusters
        clouds = [
            (-92, -16, 225, 115, BLOSSOM_LT),
            (-55, 22, 240, 95, BLOSSOM_DK),
            (95, 18, 205, 120, BLOSSOM_LT),
            (60, -24, 220, 90, BLOSSOM_DK),
            (-10, 0, 275, 130, BLOSSOM_LT),
            (18, 26, 305, 95, BLOSSOM_DK),
            (-32, -26, 280, 92, BLOSSOM_LT),
        ]
        for idx, (cx, cy, cz, d, mat) in enumerate(clouds, 1):
            parts.append(s3d.at(s3d.material(s3d.dome(f"blossom_cloud_{idx}", d, int(d * 0.58)), *mat), x=cx, y=cy, z=cz))
    return s3d.assembly("cozy_bonsai_cherry_blossom", *parts)
