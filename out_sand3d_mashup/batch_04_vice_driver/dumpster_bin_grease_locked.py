"""Heavy-duty padlocked brown restaurant grease & waste alley bin (1560x1040x1180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6B4226")
LID = ("plastic", "#22262C")
ACC = ("painted_metal", "#F4B400")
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
    parts.append(s3d.at(s3d.material(s3d.box("lid_l_9", 880, 1160, 70), *LID), x=-452, z=1220, rx=-6))
    parts.append(s3d.at(s3d.material(s3d.box("lid_r_10", 880, 1160, 70), *LID), x=452, z=1220, rx=-6))
    return s3d.assembly("dumpster_bin_grease_locked", *parts)
