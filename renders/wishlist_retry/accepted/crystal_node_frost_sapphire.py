"""Frost Sapphire Crystal Node 780x740x1240 mm seated at z=0."""
import sand3d as s3d

SNOW = ("snow", "#E6F2FA")
SAPPHIRE = ("glass", "#2878E8")
FROST_AURA = ("light", "#88D8FF")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("snow_mound", 780, 220, d2=420), *SNOW), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("sapphire_main", 260, 1020, d2=20), *SAPPHIRE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cone("sapphire_left", 180, 720, d2=16), *SAPPHIRE), x=-190, y=40, z=120, ry=-18))
        parts.append(s3d.at(s3d.material(s3d.cone("sapphire_right", 180, 760, d2=16), *SAPPHIRE), x=190, y=-40, z=120, ry=18))
        parts.append(s3d.at(s3d.material(s3d.cone("frost_aura_0", 340, 620, d2=20), *FROST_AURA), x=-120, y=-110, z=180, ry=-10))
        parts.append(s3d.at(s3d.material(s3d.cone("frost_aura_1", 340, 660, d2=20), *FROST_AURA), x=130, y=110, z=180, ry=10))
    return s3d.assembly("crystal_node_frost_sapphire", *parts)
