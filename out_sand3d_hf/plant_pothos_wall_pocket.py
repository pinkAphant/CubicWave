"""plant_pothos_wall_pocket — wall-mounted half-cone planter, trailing pothos.

260x170x520mm, wall back at +Y, front at -Y. Flat-backed faceted half-cone
terracotta wall vessel (revolved 180 deg, ceramic #BD6040) filled with soil
(soil #3E2B1E) holding a bushy crown of faceted heart-shaped leaves and 4
connected trailing leafy stems cascading cleanly down to z=0 (leaf #3E803B).
"""
import sand3d as s3d

W, D, H = 260, 170, 520
TERRA = ("ceramic", "#BD6040")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#3E803B")

VESSEL_Z = 330


def leaf(name, x, y, z, ang):
    prof = s3d.poly([(-20, -12), (-22, 8), (0, 26), (22, 8), (20, -12), (0, -20)])
    return s3d.material(
        s3d.at(s3d.extrude(name, prof, 8), x=x, y=y, z=z, rz=ang), *LEAF
    )


def build():
    profile = s3d.poly([(0, 0), (100, 0), (92, 190), (66, 190)])
    with s3d.facets(12):
        half = s3d.revolve("half_cone_vessel", profile, angle=180)
    vessel = s3d.material(s3d.at(half, y=-15, z=VESSEL_Z), *TERRA)
    soil = s3d.material(
        s3d.at(s3d.box("soil_bed", 220, 150, 38), y=-5, z=472), *SOIL
    )

    parts = [vessel, soil]

    # crown of heart-shaped leaves on the soil
    for i, (x, a) in enumerate(((-46, 4), (-12, -8), (22, 10), (50, -5),
                                (2, 0))):
        parts.append(leaf("crown_leaf_%d" % i, x, -65, 492 + 4 * i, a))

    # 4 trailing stems with leaves cascading to z = 0
    for i, tx in enumerate((-103, -32, 32, 103)):
        stem = s3d.material(
            s3d.at(s3d.cylinder("trail_stem_%d" % i, 10, 490), x=tx, y=-25,
                   z=0), *LEAF
        )
        parts.append(stem)
        for j in range(3):
            lz = 420 - 130 * j - 7 * i
            sway = j * 4
            parts.append(leaf("trail_%d_leaf_%d" % (i, j), tx + sway, -25,
                              lz, 25 * (1 if (i + j) % 2 == 0 else -1)))

    return s3d.assembly("plant_pothos_wall_pocket", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_pothos_wall_pocket.glb")
