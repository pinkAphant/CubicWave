import sand3d as s3d

PLASTIC = ("plastic", "#2C323B")
FOAM = ("foam", "#3E444E")

LENGTH = 96
WIDTH = 68
HEIGHT = 18


def build():
    base_blank = s3d.at(s3d.material(s3d.extrude("wallet_lower_hard_shell", s3d.rect(96, 68, chamfer=4), 10), *PLASTIC), z=0)
    base = s3d.shell(base_blank, 2, open="+Z")
    s3d.material(base, *PLASTIC)
    insert = s3d.at(s3d.material(s3d.box("slotted_foam_card_insert", 80, 52, 10), *FOAM), z=2)
    slot_tools = [s3d.at(s3d.box(f"card_slot_tool_{i+1}", 12, 44, 10), x=x, z=2) for i, x in enumerate((-27, -9, 9, 27))]
    insert = s3d.cut(insert, *slot_tools)
    s3d.material(insert, *FOAM)
    lid = s3d.at(s3d.material(s3d.extrude("wallet_upper_hard_shell", s3d.rect(96, 68, chamfer=4), 8), *PLASTIC), z=12)
    lid_group = s3d.group("sd_wallet_lid_group", lid)
    s3d.joint("sd_wallet_hinge", lid_group, on=s3d.bbox(base, "-X"), kind="revolute", axis="Y", range=(0, 110))
    return s3d.assembly("sd_card_wallet_case", base, insert, lid_group)
