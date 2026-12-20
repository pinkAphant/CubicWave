"""Contemporary brushed-steel hookah with a vented lotus HMD and glowing coals."""
import sand3d as s3d

STEEL = ("brushed_steel", "#767E86")
ALU = ("aluminium", "#B4BCC4")
EMBER = ("light", "#FF641A")
GLASS = ("glass", "#D8EEF2")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("hookah_base", 220, 28), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hookah_stem", 48, 390), *STEEL), z=28))
        parts.append(s3d.at(s3d.material(s3d.cone("lotus_hmd", 220, 150, d2=120), *ALU), z=418))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coal_bowl", 120, 24), *STEEL), z=568))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glowing_coals", 88, 24), *EMBER), z=592))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_bubbler", 120, 180), *GLASS), x=120, z=28))
    return s3d.assembly("hookah_lotus_hmd", *parts)
