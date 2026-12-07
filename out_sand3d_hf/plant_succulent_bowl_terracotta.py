"""plant_succulent_bowl_terracotta — echeveria rosettes in shallow terracotta.

240x240x160mm, base z=0. 12-facet terracotta dish (d=240 h=85, ceramic
#B85E3E) with sandy dressing (sand #D4C2A0), three nested rosettes of radial
pointed petals (leaf #5E8E72 / #74A383) and a branching jade stem whose top
leaf reaches z=160.
"""
import math
import sand3d as s3d

W, D, H = 240, 240, 160
TERRA = ("ceramic", "#B85E3E")
SAND = ("sand", "#D4C2A0")
LEAF_A = ("leaf", "#5E8E72")
LEAF_B = ("leaf", "#74A383")
JADE = ("leaf", "#4E7D4E")

BOWL_H = 45


def petal(name, cx, cy, az_deg, rad, length, width, z):
    a = math.radians(az_deg)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for lx, ly in ((0, -width), (length // 2, -width // 2), (length, 0),
                   (length // 2, width // 2), (0, width)):
        lx += rad
        pts.append((int(cx + lx * ca - ly * sa),
                    int(cy + lx * sa + ly * ca)))
    return s3d.at(s3d.extrude(name, s3d.poly(pts), 10), z=z)


def rosette(idx, cx, cy, mat, zoff):
    # single ring of 7 pointed petals rooted into a central bud
    parts = []
    for k in range(7):
        az = 360.0 * k / 7 + idx * 17
        parts.append(s3d.material(
            petal("rosette_%d_p%d" % (idx, k), cx, cy, az,
                  8, 48, 11, 36 + zoff + (k % 4) * 4), *mat))
    bud = s3d.material(
        s3d.at(s3d.sphere("rosette_%d_bud" % idx, 30), x=cx, y=cy, z=36),
        *mat)
    parts.append(bud)
    return parts


def build():
    parts = []
    with s3d.facets(12):
        bowl = s3d.material(
            s3d.at(s3d.shell(s3d.cylinder("terracotta_dish", 240, BOWL_H), 14,
                             open="+Z"), z=0), *TERRA)
        sand = s3d.material(
            s3d.at(s3d.cylinder("sandy_dressing", 200, 16), z=4), *SAND)
        mounds = [
            s3d.at(s3d.cylinder("mound_%d" % i, 80, 34), x=cx, y=cy, z=8)
            for i, (cx, cy) in enumerate(((-48, 26), (48, 30), (0, -48)))
        ]
    with s3d.facets(6):
        parts_r = []
        parts_r += rosette(0, -48, 26, LEAF_A, 0)
        parts_r += rosette(1, 48, 30, LEAF_B, 2)
        parts_r += rosette(2, 0, -48, LEAF_A, 4)
        jade = [
            s3d.at(s3d.cylinder("jade_trunk", 16, 108), x=58, y=-56, z=20),
            s3d.at(s3d.sphere("jade_top_leaf", 36), x=58, y=-56, z=110),
            s3d.at(s3d.sphere("jade_tip", 28), x=58, y=-56, z=132),
        ]
    parts = ([bowl, sand] + [s3d.material(m, *SAND) for m in mounds]
             + parts_r + [s3d.material(p, *JADE) for p in jade])

    return s3d.assembly("plant_succulent_bowl_terracotta", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_succulent_bowl_terracotta.glb")
