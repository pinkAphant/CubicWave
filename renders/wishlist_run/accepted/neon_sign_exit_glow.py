"""Vintage club painted_metal exit sign seated at z=0 with glowing red EXIT face and downlight lens."""
import sand3d as s3d

METAL = ("painted_metal", "#34383E")
RED = ("light", "#FF3B30")
WARM = ("light", "#FFE27A")


def build():
    parts = []
    # Base foot plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_foot", 180, 70, 16), *METAL), z=0))
    # Twin mounting posts
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 16, 16, 44), *METAL), x=-140, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 16, 16, 44), *METAL), x=140, z=16))
    # Main sign housing (460 x 70 x 200)
    parts.append(s3d.at(s3d.material(s3d.box("sign_housing", 460, 70, 200), *METAL), z=60))
    # Glowing red EXIT face on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("exit_face", 420, 10, 160), *RED), y=-35, z=80))
    # Bottom downlight lens strip
    parts.append(s3d.at(s3d.material(s3d.box("downlight_lens", 380, 48, 12), *WARM), z=52))
    return s3d.assembly("neon_sign_exit_glow", *parts)
