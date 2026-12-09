"""Goblin Kettle Pot Helm 320x320x260 mm seated at z=0: battered wide-rimmed
steel kettle helmet with riveted patch plate and crooked leather chin strap."""
import sand3d as s3d

STEEL = ("steel", "#4C5258")
LEATHER = ("leather", "#5A3824")


def build():
    with s3d.facets(10):
        rim = s3d.at(s3d.material(s3d.cylinder("kettle_rim", 320, 24), *STEEL), z=0)
        dome = s3d.at(s3d.material(s3d.dome("kettle_dome", 280, 236), *STEEL), z=24)
    patch = s3d.at(s3d.material(s3d.box("patch_plate", 110, 16, 90), *STEEL),
                    y=-128, z=90, ry=8)
    strap = s3d.at(s3d.material(s3d.box("chin_strap", 22, 16, 120), *LEATHER),
                    x=118, y=-40, z=20, ry=-14)
    return s3d.assembly("rpg_helm_goblin_kettle", rim, dome, patch, strap)
