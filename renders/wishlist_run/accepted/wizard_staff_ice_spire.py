"""Glacial Ice-Spire Staff 190x190x1760 mm seated at z=0: silvered chrome shaft wrapped in frosted glass blades around a glowing icicle core."""
import sand3d as s3d

SHAFT = ("chrome", "#CFD8E4")
ICE = ("glass", "#98D8FF")
CORE = ("light", "#70E8FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_foot", 110, 40), *SHAFT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff_shaft", 36, 1480), *SHAFT), z=40))
        parts.append(s3d.at(s3d.material(s3d.cone("ice_core", 110, 240, d2=12), *CORE), z=1520))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cone(f"ice_blade_{i}", 44, 220, d2=8), *ICE),
                                x=0, y=52, z=1540, rx=-14, rz=i * 90))
    return s3d.assembly("wizard_staff_ice_spire", *parts)
