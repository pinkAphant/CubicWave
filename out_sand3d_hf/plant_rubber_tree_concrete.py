"""plant_rubber_tree_concrete — Burgundy rubber tree in cast-concrete planter.

560x560x1240mm, floor z=0. Chamfered 12-facet concrete pot (d=300 h=320,
concrete #929699), soil bed, two upright bark stems (24x24) rising through a
branching canopy stalk that bears 14 broad oval burgundy leaves
(160x95x12) radiating outward to the full 560mm canopy.
"""
import math
import sand3d as s3d

W, D, H = 560, 560, 1240
CONCRETE = ("concrete", "#929699")
SOIL = ("soil", "#3D2A1D")
BARK = ("bark", "#5A3B2E")
LEAF = ("leaf", "#2D4A34")

POT_H = 320
LEAF_R = 206         # leaf centers; tips reach ~280 for the full 560 canopy


def leaf_profile(az_deg):
    a = math.radians(az_deg)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for lx, ly in ((80, 0), (40, 40), (0, 47), (-40, 40),
                   (-80, 0), (-40, -40), (0, -47), (40, -40)):
        pts.append((int(lx * ca - ly * sa), int(lx * sa + ly * ca)))
    return s3d.poly(pts)


def build():
    parts = []
    with s3d.facets(12):
        pot = s3d.material(
            s3d.at(s3d.chamfer(s3d.cylinder("concrete_pot", 300, POT_H), 8,
                               edges="all"), z=0), *CONCRETE)
        soil = s3d.material(
            s3d.at(s3d.cylinder("soil_bed", 268, 22), z=POT_H - 24), *SOIL)
        hub = s3d.material(
            s3d.at(s3d.cylinder("canopy_stalk", 280, 600), z=600), *BARK)
    parts += [pot, soil, hub]

    stems = [(-28, -14, 1180), (30, 18, 1240)]
    for i, (sx, sy, top) in enumerate(stems):
        parts.append(s3d.material(
            s3d.at(s3d.box("stem_%d" % i, 24, 24, top - 300),
                   x=sx, y=sy, z=300), *BARK))

    # 14 leaves on 7 spiral azimuths, unique heights, jittered repeats
    for i in range(14):
        az = i * 51.43 + (i // 7) * 9
        z = 620 + i * 40
        a = math.radians(az)
        cx = int(LEAF_R * math.cos(a))
        cy = int(LEAF_R * math.sin(a))
        parts.append(s3d.material(
            s3d.at(s3d.extrude("leaf_%d" % i, leaf_profile(az), 12),
                   x=cx, y=cy, z=z), *LEAF))

    return s3d.assembly("plant_rubber_tree_concrete", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_rubber_tree_concrete.glb")
