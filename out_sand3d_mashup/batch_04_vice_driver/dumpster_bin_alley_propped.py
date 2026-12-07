"""Battered rust-red back-alley dumpster with propped-open lid (1860x1160x1620mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#8D3B2A")
LID = ("plastic", "#1C1F24")
ACC = ("painted_metal", "#D4A017")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Commercial steel alley dumpster with fork pockets, casters, and twin lids
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_1", 140, 56), *RUBBER), x=-750, y=-420, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_2", 140, 56), *RUBBER), x=-750, y=420, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_3", 140, 56), *RUBBER), x=750, y=-420, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_4", 140, 56), *RUBBER), x=750, y=420, z=70, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("body_5", 1820, 1120, 1100), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("fork_sleeve_6", 120, 320, 160), *STEEL), x=-960, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("fork_sleeve_7", 120, 320, 160), *STEEL), x=960, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("hazard_bar_8", 1840, 26, 110), *ACC), y=-566, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("lid_l_9", 880, 1160, 70), *LID), x=-452, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("lid_r_open_10", 880, 1160, 70), *LID), x=452, y=240, z=1600, rx=48))
    return s3d.assembly("dumpster_bin_alley_propped", *parts)
