"""Cruiser pintail longboard standing on a wooden tail dock."""
import sand3d as s3d

OAK = ("oak", "#B5733A")
ALU = ("aluminium", "#23262C")
RUBBER = ("rubber", "#FF924C")


def build():
    parts = []
    # Wooden tail dock seated at z=0
    dock = s3d.at(s3d.material(s3d.box("tail_dock", 280, 260, 24), *OAK), z=0)
    parts.append(dock)

    # 4 wide rubber 70 mm wheels seated on dock at z=24
    with s3d.facets(8):
        for wx in (-104, 104):
            for wy in (-190, 190):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 70, 44), *RUBBER),
                    x=wx,
                    y=wy,
                    z=59,
                    ry=90,
                )
                parts.append(wheel)

    # Reverse-kingpin aluminium trucks connecting wheels to deck
    for sy, tag in ((-190, "f"), (190, "r")):
        hanger = s3d.at(s3d.material(s3d.box(f"truck_hanger_{tag}", 216, 48, 24), *ALU), y=sy, z=56)
        base = s3d.at(s3d.material(s3d.box(f"truck_base_{tag}", 64, 72, 16), *ALU), y=sy, z=80)
        parts.extend([hanger, base])

    # Striped oak deck (z=96..120)
    deck = s3d.at(s3d.material(s3d.box("longboard_deck", 240, 920, 24), *OAK), z=96)
    parts.append(deck)

    # Rear kicktail nose fin
    nose_fin = s3d.at(s3d.material(s3d.box("nose_fin", 180, 24, 48), *OAK), y=440, z=120)
    parts.append(nose_fin)

    return s3d.assembly("hobby_longboard_pintail_wall", *parts)
