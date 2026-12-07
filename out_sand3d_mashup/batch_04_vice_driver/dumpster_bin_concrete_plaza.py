"""Exposed-aggregate heavy concrete plaza street trash bin (680x680x1020mm)."""
import sand3d as s3d

BODY = ("concrete", "#A6ACA8")
LID = ("steel", "#343A40")
ACC = ("painted_metal", "#D0D6DC")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Street/boardwalk litter receptacle with side drop chute
    parts.append(s3d.material(s3d.box("base_1", 680, 680, 760), *BODY))
    parts.append(s3d.at(s3d.material(s3d.box("hood_2", 680, 680, 260), *LID), z=760))
    parts.append(s3d.at(s3d.material(s3d.box("drop_slot_3", 440, 700, 140), *STEEL), z=820))
    return s3d.assembly("dumpster_bin_concrete_plaza", *parts)
