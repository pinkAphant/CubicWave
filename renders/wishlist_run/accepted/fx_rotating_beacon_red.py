"""Classic spinning painted_metal emergency/club beacon seated at z=0 with translucent light dome and internal reflector."""
import sand3d as s3d

DARK = ("painted_metal", "#282C32")
RED = ("light", "#FF3828")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("beacon_base", 180, 24), *DARK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_stem", 120, 116), *DARK), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_lens", 140, 80), *RED), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("beacon_cap", 150, 20), *DARK), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reflector_core", 48, 80), *CHROME), z=140))
    return s3d.assembly("fx_rotating_beacon_red", *parts)
