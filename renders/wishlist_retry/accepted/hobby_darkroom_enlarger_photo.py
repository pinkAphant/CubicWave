"""Tabletop analog film darkroom enlarger with red safelight."""
import sand3d as s3d

BIRCH = ("birch", "#D4B488")
STEEL = ("steel", "#282C32")
RED_LIGHT = ("light", "#FF4242")
CHROME = ("chrome", "#D2D8E0")


def build():
    parts = []
    # Birch baseboard (420 x 480 x 24 at z=0)
    base = s3d.at(s3d.material(s3d.box("enlarger_baseboard", 420, 480, 24), *BIRCH), z=0)
    parts.append(base)

    # Tilted steel column (z=24..740)
    col = s3d.at(s3d.material(s3d.box("enlarger_column", 44, 44, 716), *STEEL), x=150, y=160, z=24)
    parts.append(col)

    # Horizontal arm + lamp housing + red safelight filter
    arm = s3d.at(s3d.material(s3d.box("enlarger_arm", 220, 44, 36), *STEEL), x=50, y=160, z=560)
    head = s3d.at(s3d.material(s3d.box("enlarger_lamp_head", 160, 160, 110), *STEEL), x=-20, y=60, z=520)
    lens_tube = s3d.at(s3d.material(s3d.box("enlarger_lens_tube", 64, 64, 90), *CHROME), x=-20, y=20, z=440)
    safelight = s3d.at(s3d.material(s3d.box("enlarger_safelight", 120, 120, 14), *RED_LIGHT), x=-20, y=60, z=630)
    parts.extend([arm, head, lens_tube, safelight])

    # Easel frame on baseboard
    easel = s3d.at(s3d.material(s3d.box("enlarger_easel", 240, 240, 16), *STEEL), x=-20, y=-40, z=24)
    parts.append(easel)

    return s3d.assembly("hobby_darkroom_enlarger_photo", *parts)
