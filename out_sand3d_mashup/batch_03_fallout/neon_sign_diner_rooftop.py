"""Wide atomic-diner rooftop letter-box neon marquee sign (3200x560x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C8342A")
NEON1 = ("light", "#FFE468")
NEON2 = ("light", "#48F0FF")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_beam_l", 180, 560, 260), *STEEL), x=-1067, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_beam_r", 180, 560, 260), *STEEL), x=1066, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_box", 3200, 320, 1300), *BODY), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_top", 3040, 360, 110), *NEON1), z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_mid", 2920, 360, 140), *NEON2), z=840))
    return s3d.assembly("neon_sign_diner_rooftop", *parts)
