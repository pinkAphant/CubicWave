"""Coal seam outcrop with glossy jet-black anthracite chunks (1020x940x760mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#5C5D60')
ORE_MAT = ('rock', '#1F2024')
SUB_MAT = ('rock', '#44464A')


def build():
    parts = []
    with s3d.facets(7):
        main = s3d.cone("rock_main", 1020, 760, 428)
        sub1 = s3d.at(s3d.cone("rock_sub_1", 632, 547, 244), x=-260, y=140, z=0, rz=24)
        sub2 = s3d.at(s3d.cone("rock_sub_2", 591, 501, 224), x=270, y=-130, z=0, rz=-18)
        parts.extend([s3d.material(main, *ROCK_MAT), s3d.material(sub1, *SUB_MAT), s3d.material(sub2, *SUB_MAT)])
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate(((-190, -220, 290, 140, 18, -22), (180, -200, 340, 150, 14, 24), (20, -260, 210, 130, 26, 6), (-140, 190, 380, 135, -20, -16), (170, 170, 310, 125, -18, 20), (0, 20, 516, 145, 8, -10))):
        vein = s3d.at(s3d.chamfer(s3d.box("ore_vein_%d" % i, s, int(s * 0.78), int(s * 0.72)), 18), x=ox, y=oy, z=oz, rx=rx, ry=ry)
        parts.append(s3d.material(vein, *ORE_MAT))
    return s3d.assembly("ore_rock_coal", *parts)
