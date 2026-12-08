"""Crystal Prism Reader Stand 660x660x1420 mm seated at z=0: three-legged brass stand holding a transparent glass tablet illuminated from below by a glowing teal prism."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8F4FF")
LIGHT = ("light", "#48F0D8")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 44, 920), *BRASS), x=0, y=220, z=0, rx=12, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 120, 80), *BRASS), z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem", 56, 220), *BRASS), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("prism_base", 220, 60), *BRASS), z=1100))
        parts.append(s3d.at(s3d.material(s3d.cone("prism_light", 180, 220, d2=20), *LIGHT), z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("prism_cap", 200, 40), *BRASS), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("tablet_frame", 520, 360, 36), *BRASS), z=1120, rx=-22))
    parts.append(s3d.at(s3d.material(s3d.box("tablet_glass", 460, 300, 24), *GLASS), z=1140, rx=-22))
    return s3d.assembly("spell_lectern_crystal_prism", *parts)
