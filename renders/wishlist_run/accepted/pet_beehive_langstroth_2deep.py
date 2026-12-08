"""Two-deep finger-jointed Langstroth beehive on stand with telescoping cover."""
import sand3d as s3d

PINE = ("pine", "#F4F4F0")
GOLD = ("painted_metal", "#FFCA3A")
ALU = ("aluminium", "#D0D6DC")
DARK = ("oak", "#6E4A2B")


def build():
    parts = []
    # Four corner stand legs seated at z=0
    for i, (lx, ly) in enumerate(((-220, -170), (220, -170), (-220, 170), (220, 170))):
        parts.append(s3d.at(s3d.material(s3d.box("stand_leg_%d" % i, 40, 40, 120), *DARK), x=lx, y=ly, z=0))
    # Stand platform
    parts.append(s3d.at(s3d.material(s3d.box("hive_stand", 520, 420, 24), *DARK), z=120))

    # Lower brood box (240 mm) + upper honey super (240 mm) = 480 mm
    parts.append(s3d.at(s3d.material(s3d.box("brood_box", 480, 380, 240), *PINE), z=144))
    parts.append(s3d.at(s3d.material(s3d.box("honey_super", 480, 380, 240), *GOLD), z=384))

    # Finger-jointed corner battens on brood box
    for i, (jx, jy) in enumerate(((-244, -194), (244, -194), (-244, 194), (244, 194))):
        parts.append(s3d.at(s3d.material(s3d.box("corner_batten_%d" % i, 16, 16, 240), *DARK), x=jx, y=jy, z=144))

    # Landing board entrance at front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("landing_board", 220, 60, 18), *PINE), y=-210, z=144))

    # Telescoping aluminium outer cover (z=624..740)
    parts.append(s3d.at(s3d.material(s3d.box("alu_cover", 500, 400, 116), *ALU), z=624))
    return s3d.assembly("pet_beehive_langstroth_2deep", *parts)
