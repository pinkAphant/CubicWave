"""Cast-iron autumn patio chiminea with glowing hearth mouth."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
BODY = ("painted_metal", "#383C42")
EMBER = ("light", "#FF6220")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -180), (-156, 90), (156, 90))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chiminea_leg_{i}", 32, 220), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chiminea_belly", 540, 420), *BODY), z=220))
        parts.append(s3d.at(s3d.material(s3d.cone("chiminea_flue", 340, 640, d2=120), *BODY), z=640))
    parts.append(s3d.at(s3d.material(s3d.box("chiminea_hearth_mouth", 220, 40, 220), *EMBER), y=-250, z=280))
    return s3d.assembly("sd_harvest_firepit_cast_iron_chiminea_owl", *parts)
