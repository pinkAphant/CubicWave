"""Vintage club painted_metal exit sign seated at z=0 with glowing red EXIT face and downlight lens."""
import sand3d as s3d

METAL = ("painted_metal", "#34383E")
RED = ("light", "#FF3B30")
WARM = ("light", "#FFE29A")


def build():
    parts = []
    # Base foot seated at z=0
    foot = s3d.at(s3d.material(s3d.box("sign_foot", 160, 70, 24), *METAL), z=0)
    # Main sign housing (460 x 70 x 260)
    housing = s3d.at(s3d.material(s3d.box("sign_housing", 460, 70, 236), *METAL), z=24)
    # Glowing red EXIT face on front (-Y)
    face = s3d.at(s3d.material(s3d.box("exit_face", 420, 12, 196), *RED), y=-32, z=44)
    # Bottom downlight lens under housing
    downlight = s3d.at(s3d.material(s3d.box("downlight_lens", 380, 48, 14), *WARM), y=-10, z=14)
    parts.extend([foot, housing, face, downlight])
    return s3d.assembly("neon_sign_exit_glow", *parts)
