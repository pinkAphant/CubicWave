"""bath_wastebasket_pedal — 220x260x320 mm 12-facet pedal wastebasket, lid_hinge at +Y."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B4BCC2")
LINER = ("plastic", "#2B2F34")
RUBBER = ("rubber", "#232629")


def build():
    with s3d.facets(12):
        drum = s3d.at(s3d.material(
            s3d.shell(s3d.cylinder("steel_drum", 220, 290), 12, open="+Z"), *STEEL), z=0)
        liner = s3d.at(s3d.material(
            s3d.cylinder("trash_liner", 188, 272), *LINER), z=8)
        lid = s3d.at(s3d.material(s3d.dome("domed_lid", 220, 30), *STEEL), z=290)
    lid_group = s3d.group("lid_leaf", lid)
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(drum, "+Y-Z"),
              kind="revolute", axis="X", range=(0, 90))
    # front foot pedal lever, overlapping the drum wall so it stays connected
    pedal = s3d.at(s3d.material(
        s3d.box("foot_pedal", 55, 40, 24), *RUBBER), y=-129, z=4)
    return s3d.assembly("bath_wastebasket_pedal", drum, liner, pedal, lid_group)
