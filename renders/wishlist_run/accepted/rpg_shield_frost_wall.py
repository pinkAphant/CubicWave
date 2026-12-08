"""Frostbound Ice-Wall Shield 660x170x980 mm seated at z=0: jagged glass glacier slab with steel straps and snow crest."""
import sand3d as s3d

GLASS = ("glass", "#98dcff")
STEEL = ("steel", "#424a54")
SNOW = ("snow", "#eef6fc")


def build():
    parts = []
    # jagged glacier slab (660 wide)
    slab = s3d.at(s3d.box("frost_slab", 660, 44, 900), z=80)
    parts.append(s3d.material(slab, *GLASS))
    # snow crest along the top edge
    crest = s3d.at(s3d.box("snow_crest", 660, 60, 60), z=920)
    parts.append(s3d.material(crest, *SNOW))
    # vertical steel reinforcement straps
    for i, x in enumerate((-220, 0, 220)):
        strap = s3d.at(s3d.box("frost_strap_%d" % i, 40, 60, 840), x=x, y=-30, z=80)
        parts.append(s3d.material(strap, *STEEL))
    # horizontal steel bands
    for i, z in enumerate((200, 500, 800)):
        band = s3d.at(s3d.box("frost_band_%d" % i, 660, 56, 40), y=-30, z=z)
        parts.append(s3d.material(band, *STEEL))
    # rear grip handle
    with s3d.facets(8):
        grip = s3d.at(s3d.cylinder("frost_grip", 34, 160), y=52, z=430)
        parts.append(s3d.material(grip, *STEEL))
    return s3d.assembly("rpg_shield_frost_wall", *parts)
