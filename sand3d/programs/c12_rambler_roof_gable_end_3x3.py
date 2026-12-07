"""Gable-verge 6:12 roof slope with raked bargeboard and rafter tails."""
import sand3d as s3d

ROOF = ("painted_metal", "#373e45")
BIRCH = ("birch", "#f2efe8")
WALNUT = ("walnut", "#6b482e")
PIECE_META = {"colliderMode": "trimesh"}

# Cross-sections live in the (y, z) plane; x is the extrusion axis.
DECK = [(-1500, 0), (1500, 1340), (1500, 1465), (-1500, 125)]
BARGE = [(-1500, 0), (1500, 1340), (1500, 1500), (-1500, 166)]
RIB = [(-1500, 115), (1500, 1455), (1500, 1500), (-1500, 160)]


def slab(name, pts_yz, x0, x1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly([(z, y) for y, z in pts_yz]), x1 - x0),
                ry=-90, x=x1)
    return s3d.material(ob, *material)


def build():
    parts = [slab("roof_deck", DECK, -1630, 1650, ROOF),
             slab("gable_bargeboard", BARGE, -1650, -1630, BIRCH)]
    for i, cx in enumerate(range(-1400, 1401, 400)):
        parts.append(slab(f"standing_seam_{i}", RIB, cx - 15, cx + 15, ROOF))
    for i, cx in enumerate((-1200, -600, 0, 600, 1200)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rafter_tail_{i}", 90, 400, 180), x=cx, y=-1300, z=0),
            *WALNUT))
    return s3d.assembly("c12_rambler_roof_gable_end_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_gable_end_3x3.glb")
