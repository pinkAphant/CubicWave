"""Symmetric 6:12 ridge bay with a vented cap astride the apex."""
import sand3d as s3d

ROOF = ("painted_metal", "#373e45")
CAP = ("painted_metal", "#2a3036")
PIECE_META = {"colliderMode": "trimesh"}

GABLE = [(-1500, 0), (1500, 0), (0, 750)]
CAP_TRI = [(-180, 750), (180, 750), (0, 900)]
# Ribs hug each slope: surface z = 750 - 0.5 * abs(y); bottom embedded 10 mm.
RIB_S = [(-1440, 20), (-60, 710), (-60, 745), (-1440, 55)]
RIB_N = [(60, 710), (1440, 20), (1440, 55), (60, 745)]


def slab(name, pts_yz, x0, x1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly([(z, y) for y, z in pts_yz]), x1 - x0),
                ry=-90, x=x1)
    return s3d.material(ob, *material)


def build():
    parts = [slab("ridge_roof_body", GABLE, -1500, 1500, ROOF),
             slab("vented_ridge_cap", CAP_TRI, -1500, 1500, CAP)]
    for i, cx in enumerate(range(-1250, 1251, 500)):
        parts.append(slab(f"seam_south_{i}", RIB_S, cx - 15, cx + 15, CAP))
        parts.append(slab(f"seam_north_{i}", RIB_N, cx - 15, cx + 15, CAP))
    return s3d.assembly("c12_rambler_roof_ridge_cap_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_ridge_cap_3x3.glb")
