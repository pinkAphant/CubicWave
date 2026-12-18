"""Rock-bar steel neon guitar sign seated at z=0 with red body and yellow fretboard."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
RED_NEON = ("light", "#FF3B30")
YELLOW_NEON = ("light", "#FFE066")
WHITE_NEON = ("light", "#F4F6FA")


def build():
    parts = []
    # Steel floor base seated at z=0 (460 x 120 x 24)
    base = s3d.at(s3d.material(s3d.box("sign_base", 460, 120, 24), *STEEL), z=0)
    parts.append(base)

    # Double-cutaway guitar body (260 x 260 x 340) at z=24..364, y=+18
    body = s3d.at(s3d.material(s3d.box("guitar_body", 260, 26, 340), *RED_NEON), x=0, y=18, z=24)
    parts.append(body)

    # Yellow fretboard neck (64 x 24 x 280) at z=364..644, y=+18
    neck = s3d.at(s3d.material(s3d.box("fretboard_neck", 64, 24, 280), *YELLOW_NEON), x=0, y=18, z=364)
    parts.append(neck)

    # White neon headstock (110 x 24 x 96) at z=644..740, y=+18
    headstock = s3d.at(s3d.material(s3d.box("headstock", 110, 24, 96), *WHITE_NEON), x=0, y=18, z=644)
    parts.append(headstock)

    return s3d.assembly("neon_sign_electric_guitar", *parts)
