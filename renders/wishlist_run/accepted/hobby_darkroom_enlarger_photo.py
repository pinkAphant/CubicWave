"""Tabletop analog film darkroom enlarger with tilted column, bellows head, and easel."""
import sand3d as s3d

BIRCH = ("birch", "#D4B488")
STEEL = ("steel", "#282C32")
RED_LIGHT = ("light", "#FF4242")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    # Birch baseboard (420 x 480 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("enlarger_baseboard", 420, 480, 24), *BIRCH), z=0))

    # Tilted steel column rising from baseboard
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("enlarger_column", 32, 680), *STEEL), x=140, y=160, z=24, ry=-6))

    # Lamp housing head + red safelight filter + bellows cone + lens + easel frame
    parts.append(s3d.at(s3d.material(s3d.box("enlarger_lamp_head", 180, 220, 90), *STEEL), x=20, y=20, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("enlarger_safelight", 110, 16, 48), *RED_LIGHT), x=20, y=-96, z=580))
    parts.append(s3d.at(s3d.material(s3d.box("enlarger_bellows", 120, 120, 110), *BLACK), x=20, y=20, z=450))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("enlarger_lens", 48, 56), *STEEL), x=20, y=20, z=394))

    # Easel frame resting on baseboard
    parts.append(s3d.at(s3d.material(s3d.box("enlarger_easel", 260, 260, 16), *BIRCH), x=-20, y=-20, z=24))

    return s3d.assembly("hobby_darkroom_enlarger_photo", *parts)
