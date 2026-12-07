"""Post office brass-and-oak P.O. Box wall bank with two hinged hero boxes."""
import sand3d as s3d

OAK = ("oak", "#5C3C24")
BRASS = ("brass", "#D4A446")
GLASS = ("glass", "#DCEBF0")
ENVELOPE = ("plastic", "#F4F0E6")

WIDTH = 1200
DEPTH = 420
HEIGHT = 1620


def build():
    parts = []
    # Dark oak moulded surround frame (1200 x 394 x 1620) hollowed all the way through for hero P.O. boxes
    cab_outer = s3d.at(s3d.material(s3d.box("po_oak_surround", WIDTH, DEPTH - 26, HEIGHT), *OAK), y=13, z=0)
    cut_a = s3d.at(s3d.box("po_hero_cav_a", 224, 420, 200), x=-375, y=13, z=560)
    cut_b = s3d.at(s3d.box("po_hero_cav_b", 224, 420, 200), x=-125, y=13, z=560)
    cabinet = s3d.cut(cab_outer, cut_a, cut_b)
    parts.append(cabinet)

    # 4x5 grid of brushed brass postal lockbox faces (18 static + 2 hinged hero doors)
    for row in range(5):
        rz = 320 + row * 240
        for col in range(4):
            cx = -375 + col * 250
            is_hero_a = (row == 1 and col == 0)
            is_hero_b = (row == 1 and col == 1)
            plate = s3d.at(
                s3d.material(s3d.box(f"po_face_{row}_{col}", 224, 18, 200), *BRASS),
                x=cx,
                y=-190,
                z=rz,
            )
            peek = s3d.at(
                s3d.material(s3d.box(f"po_peek_{row}_{col}", 96, 12, 48), *GLASS),
                x=cx,
                y=-196,
                z=rz + 110,
            )
            knob = s3d.at(
                s3d.material(s3d.box(f"po_dial_{row}_{col}", 32, 16, 32), *BRASS),
                x=cx + 50,
                y=-202,
                z=rz + 40,
            )
            if is_hero_a:
                grp = s3d.group("po_door_a_grp", plate, peek, knob)
                parts.append(s3d.joint("po_door_a", grp, on=s3d.bbox(cabinet, "-Y"), kind="revolute", axis="-Z", range=(0, 115)))
            elif is_hero_b:
                grp = s3d.group("po_door_b_grp", plate, peek, knob)
                parts.append(s3d.joint("po_door_b", grp, on=s3d.bbox(cabinet, "-Y"), kind="revolute", axis="-Z", range=(0, 115)))
            else:
                parts.extend([plate, peek, knob])

    return s3d.assembly("post_po_box_bank", *parts)
