"""Combo ultrasonic mist humidifier and glowing Himalayan salt-crystal bowl."""
import sand3d as s3d

PLASTIC = ("plastic", "#2E323A")
SALT = ("light", "#FF9860")
MIST = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(16):
        base = s3d.at(s3d.cylinder("humidifier_base", 158, 48), z=0)
        parts.append(s3d.material(base, *PLASTIC))
        bowl = s3d.at(s3d.sphere("salt_crystal_bowl", 118), z=48)
        parts.append(s3d.material(bowl, *SALT))
        mist = s3d.at(s3d.cylinder("mist_column", 42, 127), z=48)
        parts.append(s3d.material(mist, *MIST))
    return s3d.assembly("diffuser_salt_mist_combo", *parts)
