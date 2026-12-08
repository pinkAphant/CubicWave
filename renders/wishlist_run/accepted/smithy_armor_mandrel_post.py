"""Armor-Smithing Forming Mandrel 560x560x1140 mm seated at z=0: oak block base, curved steel dome stake, leather mallet."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
STEEL = ("steel", "#646C76")
LEATHER = ("leather", "#5A3824")


def build():
    parts = []
    with s3d.facets(10):
        base = s3d.chamfer(s3d.box("mandrel_oak_base", 560, 560, 220), 20)
        parts.append(s3d.material(s3d.at(base, z=0), *OAK))
        # Curved dome stake rising from the base
        collar = s3d.at(s3d.cylinder("stake_collar", 220, 60), z=220)
        parts.append(s3d.material(collar, *STEEL))
        dome = s3d.at(s3d.dome("stake_dome", 200, 420), z=280)
        parts.append(s3d.material(dome, *STEEL))
        # Leather mallet resting against the stake
        mallet_head = s3d.at(s3d.cylinder("mallet_head", 110, 220), ry=90, x=-110, y=-180, z=275)
        parts.append(s3d.material(mallet_head, *LEATHER))
        mallet_handle = s3d.at(s3d.cylinder("mallet_handle", 34, 340), x=120, y=-180, z=275, ry=90)
        parts.append(s3d.material(mallet_handle, *OAK))
    return s3d.assembly("smithy_armor_mandrel_post", *parts)
