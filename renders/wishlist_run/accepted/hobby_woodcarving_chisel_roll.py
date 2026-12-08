"""Unrolled canvas tool roll displaying six woodcarving gouges and mallet."""
import sand3d as s3d

FABRIC = ("fabric", "#8C7A5B")
OAK = ("oak", "#9C6B3B")
STEEL = ("steel", "#D0D6DC")
WALNUT = ("walnut", "#5A3820")


def build():
    parts = []
    # Canvas mat (340 x 240 x 12)
    parts.append(s3d.at(s3d.material(s3d.box("canvas_mat", 340, 240, 12), *FABRIC), z=0))

    # 6 woodcarving gouges with oak handles and steel blades
    with s3d.facets(8):
        for i in range(6):
            hx = -130 + i * 34
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gouge_handle_{i}", 22, 110), *OAK), x=hx, y=45, z=12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gouge_blade_{i}", 10, 110), *STEEL), x=hx, y=-65, z=16))

        # Turned walnut carver's mallet
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_head", 48, 95), *WALNUT), x=105, y=10, z=32, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_handle", 18, 140), *OAK), x=105, y=10, z=12))

    return s3d.assembly("hobby_woodcarving_chisel_roll", *parts)
