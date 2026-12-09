"""Wood tripod plant stand suspending a macrame pothos planter."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
CORD = ("fabric", "#F4EFE4")
POT = ("ceramic", "#E8E4DA")
LEAF = ("leaf", "#248A3E")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -160), (-138, 80), (138, 80))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 28, 1240), *OAK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_crown", 48, 120), *OAK), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hanger_cord", 12, 220), *CORD), z=1020))
        parts.append(s3d.at(s3d.material(s3d.cone("macrame_pot", 120, 140, d2=180), *POT), z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("pothos_leaf_1", 90), *LEAF), x=-90, y=-40, z=820))
        parts.append(s3d.at(s3d.material(s3d.sphere("pothos_leaf_2", 80), *LEAF), x=90, y=40, z=840))
        parts.append(s3d.at(s3d.material(s3d.sphere("pothos_leaf_3", 70), *LEAF), x=0, y=-90, z=760))
    return s3d.assembly("cozy_macrame_plant_hanger_stand", *parts)
