"""Carved hardwood Y-fork slingshot with latex bands and leather pouch on stand."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
RUBBER = ("rubber", "#FFCA3A")
LEATHER = ("leather", "#6E3820")
OAK = ("oak", "#9C6B3B")


def build():
    parts = []
    # Oak display stand seated at z=0 (120 x 85 x 16)
    stand = s3d.at(s3d.material(s3d.box("slingshot_stand", 120, 85, 16), *OAK), z=0)
    parts.append(stand)

    # Carved hardwood Y-fork slingshot (z=16..195)
    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.cylinder("walnut_handle", 22, 85), *WALNUT), z=16)
        fork_l = s3d.at(s3d.material(s3d.cylinder("walnut_fork_l", 18, 105), *WALNUT), x=-22, z=100, ry=22)
        fork_r = s3d.at(s3d.material(s3d.cylinder("walnut_fork_r", 18, 105), *WALNUT), x=22, z=100, ry=-22)
        parts.extend([handle, fork_l, fork_r])

    # Flat latex bands and leather pouch
    band_l = s3d.at(s3d.material(s3d.box("latex_band_l", 10, 10, 65), *RUBBER), x=-32, z=130)
    band_r = s3d.at(s3d.material(s3d.box("latex_band_r", 10, 10, 65), *RUBBER), x=32, z=130)
    pouch = s3d.at(s3d.material(s3d.box("leather_pouch", 68, 14, 24), *LEATHER), z=128)
    parts.extend([band_l, band_r, pouch])

    return s3d.assembly("hobby_slingshot_wood_leather", *parts)
