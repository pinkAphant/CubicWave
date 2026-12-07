"""Low 3:12 shed roof with exposed walnut ceiling beams and drip fascia."""
import sand3d as s3d

ROOF = ("painted_metal", "#373e45")
WALNUT = ("walnut", "#6b482e")
ALU = ("aluminium", "#cfd4d9")
PIECE_META = {"colliderMode": "trimesh"}

# 3:12: underside rises 750 mm across the 3000 mm depth.
DECK = [(-1500, 0), (1500, 750), (1500, 865), (-1500, 115)]
RIB = [(-1500, 105), (1500, 855), (1500, 900), (-1500, 150)]
# Beam underside clamped to the floor plane at the low edge.
BEAM = [(-1140, 0), (1400, 635), (1400, 725), (-1140, 90)]


def slab(name, pts_yz, x0, x1, material):
    ob = s3d.at(s3d.extrude(name, s3d.poly([(z, y) for y, z in pts_yz]), x1 - x0),
                ry=-90, x=x1)
    return s3d.material(ob, *material)


def build():
    parts = [slab("shed_roof_deck", DECK, -1500, 1500, ROOF)]
    for i, cx in enumerate(range(-1250, 1251, 500)):
        parts.append(slab(f"standing_seam_{i}", RIB, cx - 15, cx + 15, ROOF))
    for i, cx in enumerate(range(-1250, 1251, 500)):
        parts.append(slab(f"ceiling_beam_{i}", BEAM, cx - 60, cx + 60, WALNUT))
    parts.append(s3d.material(
        s3d.at(s3d.box("low_eave_fascia", 3000, 60, 140), y=-1440, z=0), *ALU))
    parts.append(s3d.material(
        s3d.at(s3d.box("high_eave_fascia", 3000, 60, 150), y=1440, z=745), *ALU))
    return s3d.assembly("c12_rambler_roof_shed_low_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_roof_shed_low_3x3.glb")
