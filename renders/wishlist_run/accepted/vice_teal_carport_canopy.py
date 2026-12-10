"""Vice City C12 electric teal and chrome cantilevered retro carport canopy."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
DARK = ("painted_metal", "#22262C")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Twin angled steel posts seated at z=0
    for side, sx in (("left", -820), ("right", 820)):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_base_{side}", 160, 160, 40), *CHROME), x=sx, y=960, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{side}", 90, 90, 2240), *CHROME), x=sx, y=960, z=40))

    # Main cantilevered teal roof canopy (2200 x 1800 x 160 at z=2240..2400)
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1800, 1800, 160), *TEAL), x=0, y=100, z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_trim", 1820, 1820, 40), *CHROME), x=0, y=100, z=2240))

    # Under-canopy neon light bar
    parts.append(s3d.at(s3d.material(s3d.box("light_bar", 1200, 60, 24), *LIGHT), x=0, y=-400, z=2216))

    return s3d.assembly("vice_teal_carport_canopy", *parts)
