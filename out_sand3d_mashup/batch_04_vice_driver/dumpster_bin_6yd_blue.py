"""Large 6-yard commercial front-load blue dumpster with fork pockets (2140x1480x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1D4E89")
LID = ("plastic", "#1B1F24")
ACC = ("painted_metal", "#FFAA00")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Commercial steel alley dumpster with fork pockets, casters, and twin lids
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_1", 140, 56), *RUBBER), x=-880, y=-570, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_2", 140, 56), *RUBBER), x=-880, y=570, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_3", 140, 56), *RUBBER), x=880, y=-570, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_4", 140, 56), *RUBBER), x=880, y=570, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("body_5", 2080, 1420, 1520), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("fork_sleeve_6", 120, 320, 160), *STEEL), x=-1090, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("fork_sleeve_7", 120, 320, 160), *STEEL), x=1090, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("hazard_bar_8", 2100, 26, 110), *ACC), y=-716, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("lid_l_9", 1010, 1460, 70), *LID), x=-517, z=1640, rx=-6))
    parts.append(s3d.at(s3d.material(s3d.box("lid_r_10", 1010, 1460, 70), *LID), x=517, z=1640, rx=-6))
    return s3d.assembly("dumpster_bin_6yd_blue", *parts)
