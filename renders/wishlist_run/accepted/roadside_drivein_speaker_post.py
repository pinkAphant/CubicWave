"""Retro drive-in theater twin-speaker post with glowing lamp (420x360x1280 mm)."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
CONCRETE = ("concrete", "#787A74")
ALU = ("aluminium", "#C4CCD2")
AMBER = ("light", "#FF9A28")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("concrete_base", 360, 120), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steel_post", 64, 1160), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_globe", 140, 140), *AMBER), z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_cap", 160, 24), *STEEL), z=1256))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar", 32, 420), *STEEL), x=-210, z=960, ry=90))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"speaker_{sx}", 180, 120), *ALU), x=sx * 120, z=840))
    return s3d.assembly("roadside_drivein_speaker_post", *parts)
