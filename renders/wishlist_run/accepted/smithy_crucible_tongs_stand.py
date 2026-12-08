"""Crucible & Tongs Tool Stand 620x480x960 mm seated at z=0: steel tripod rack holding tongs, slag spoon, and glowing crucible."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
CLAY = ("ceramic", "#6E4A38")
EMBER = ("light", "#FF7822")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-220, -160), (220, -160), (0, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rack_leg_{i}", 36, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_shelf", 520, 360, 36), *STEEL), z=880))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("crucible_body", 220, 260, d2=280), *CLAY), x=-120, y=20, z=916))
        parts.append(s3d.at(s3d.material(s3d.cylinder("molten_pool", 240, 24), *EMBER), x=-120, y=20, z=1152))
    parts.append(s3d.at(s3d.material(s3d.box("tongs_arm_1", 22, 320, 22), *STEEL), x=120, y=-20, z=916))
    parts.append(s3d.at(s3d.material(s3d.box("tongs_arm_2", 22, 320, 22), *STEEL), x=160, y=-20, z=916, rz=8))
    parts.append(s3d.at(s3d.material(s3d.box("slag_spoon_handle", 24, 260, 20), *STEEL), x=220, y=0, z=916))
    return s3d.assembly("smithy_crucible_tongs_stand", *parts)
