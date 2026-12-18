"""Frostbound Ice-Wall Shield 660x170x980 mm seated at z=0: jagged glass glacier slab with iron straps and snow crest."""
import sand3d as s3d

GLASS = ("glass", "#98dcff")
STEEL = ("steel", "#424a54")
SNOW = ("snow", "#eef6fc")


def build():
    parts = []
    # jagged glacier slab (660 wide)
    slab = s3d.at(s3d.material(s3d.box("glacier_slab", 660, 110, 900), *GLASS), z=0)
    parts.append(slab)
    # iron straps across the face
    for i, z in enumerate((220, 480, 740)):
        parts.append(s3d.at(s3d.material(s3d.box(f"iron_strap_{i}", 660, 24, 40), *STEEL), y=-62, z=z))
    # snow crest along the top
    parts.append(s3d.at(s3d.material(s3d.box("snow_crest", 660, 118, 80), *SNOW), z=900))
    # rear grip boss
    parts.append(s3d.at(s3d.material(s3d.box("grip_boss", 120, 60, 220), *STEEL), y=85, z=380))
    return s3d.assembly("rpg_shield_frost_wall", *parts)
