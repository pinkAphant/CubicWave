"""6:12 rambler roof slope with standing seams, soffit, and eave gutter."""
import sand3d as s3d

ROOF = ("painted_metal", "#373e45")
BIRCH = ("birch", "#f2efe8")
ALU = ("aluminium", "#cfd4d9")
PIECE_META = {"colliderMode": "trimesh"}

SOFFIT = [(-1500, 0), (1500, 1340), (1500, 1360), (-1500, 20)]
DECK = [(-1500, 16), (1500, 1356), (1500, 1465), (-1500, 125)]
RIB = [(-1500, 115), (1500, 1455), (1500, 1500), (-1500, 160)]


def slab(name, pts_yz, x0, x1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly([(z, y) for y, z in pts_yz]), x1 - x0),
                ry=-90, x=x1)
    return s3d.material(ob, *material)


def build():
    parts = [slab("soffit_ceiling", SOFFIT, -1500, 1500, BIRCH),
             slab("roof_deck", DECK, -1500, 1500, ROOF)]
    for i, cx in enumerate(range(-1500, 1501, 500)):
        cx = max(-1485, min(1485, cx))
        parts.append(slab(f"standing_seam_{i}", RIB, cx - 15, cx + 15, ROOF))
    gutter = s3d.material(
        s3d.at(s3d.cylinder("eave_gutter", 120, 3000), ry=90, x=-1500, y=-1440, z=60),
        *ALU)
    parts.append(gutter)
    return s3d.assembly("c12_rambler_roof_slope_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_slope_3x3.glb")
