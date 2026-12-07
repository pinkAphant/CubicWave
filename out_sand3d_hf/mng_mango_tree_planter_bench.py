"""Courtyard hexagonal teak planter bench surrounding a carved stone bed with a branching mango tree and hanging fruits."""
import math
import sand3d as s3d

RING_D = 1600
INNER_D = 880
SEAT_Z = 420

ROCK = ("rock", "#787D82")
SOIL = ("soil", "#4B3624")
TEAK = ("walnut", "#6E4222")
BARK = ("bark", "#5A3B28")
LEAF = ("leaf", "#2E7D4F")
MANGO = ("glossy_plastic", "#F5A623")


def build():
    parts = []
    with s3d.facets(6):
        # Hexagonal stone planter rim seated at z = 0..420
        planter_rim = s3d.cylinder("planter_stone_rim", INNER_D + 160, SEAT_Z)
        planter_cav = s3d.at(s3d.cylinder("planter_stone_cav", INNER_D, 140), z=SEAT_Z - 140)
        planter_rim = s3d.cut(planter_rim, planter_cav)
        s3d.material(planter_rim, *ROCK)
        s3d.at(planter_rim, z=0)
        parts.append(planter_rim)

        # Soil bed inside planter
        soil_bed = s3d.at(
            s3d.material(s3d.cylinder("planter_soil_bed", INNER_D - 8, 120), *SOIL),
            z=260,
        )
        parts.append(soil_bed)

        # Hexagonal teak bench ring seated flush on stone rim at z = SEAT_Z
        bench_ring = s3d.tube("hex_teak_bench_ring", RING_D, INNER_D + 120, 48)
        s3d.material(bench_ring, *TEAK)
        s3d.at(bench_ring, z=SEAT_Z)
        parts.append(bench_ring)

    # Six radial bench leg supports at r = 660 (clear of stone rim 520)
    for i in range(6):
        rad = math.radians(i * 60)
        rx = int(round(math.cos(rad) * 660))
        ry = int(round(math.sin(rad) * 660))
        leg = s3d.at(
            s3d.material(s3d.box(f"bench_support_leg_{i}", 80, 200, SEAT_Z), *TEAK),
            x=rx, y=ry, z=0, rz=i * 60 + 90,
        )
        parts.append(leg)

    # Gnarled mango tree trunk & branches rising from soil directly into central canopy
    with s3d.facets(8):
        trunk = s3d.at(
            s3d.material(s3d.cylinder("mango_tree_trunk", 220, 1180), *BARK),
            z=360,
        )
        branch_l = s3d.at(
            s3d.material(s3d.cylinder("tree_branch_left", 110, 480), *BARK),
            x=-160, z=1140, ry=-32,
        )
        branch_r = s3d.at(
            s3d.material(s3d.cylinder("tree_branch_right", 110, 480), *BARK),
            x=160, z=1140, ry=32,
        )
        parts.extend([trunk, branch_l, branch_r])

    # Layered emerald foliage canopy clusters overlapping trunk & each other
    with s3d.facets(10):
        for i, (cx, cy, cz, cd) in enumerate((
            (0, 0, 1440, 740),
            (-240, -130, 1340, 540),
            (240, 120, 1360, 540),
            (80, -220, 1380, 500),
            (-120, 220, 1400, 500),
        )):
            canopy = s3d.at(
                s3d.material(s3d.sphere(f"foliage_cluster_{i}", cd), *LEAF),
                x=cx, y=cy, z=cz,
            )
            parts.append(canopy)

        # Hanging golden mango fruits embedded in lower canopy edges
        for i, (fx, fy, fz) in enumerate((
            (-240, -180, 1290),
            (240, 150, 1310),
            (100, -250, 1330),
            (-140, 240, 1340),
        )):
            mango = s3d.at(
                s3d.material(s3d.sphere(f"hanging_mango_{i}", 110), *MANGO),
                x=fx, y=fy, z=fz,
            )
            parts.append(mango)

    return s3d.assembly("mng_mango_tree_planter_bench", *parts)
