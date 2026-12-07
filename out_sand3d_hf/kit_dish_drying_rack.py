"""Countertop sink-side dish drying rack seated at z=0."""
import sand3d as s3d

TRAY = ("plastic", "#D8DDE2")
STEEL = ("brushed_steel", "#C5CBD1")
CERAMIC = ("ceramic", "#F4F0E7")


def build():
    # Sloped matte plastic drainboard tray + side pour spout lip (440 x 320 overall)
    tray = s3d.at(s3d.material(s3d.box("drainboard_tray", 418, 320, 16), *TRAY), x=11, z=0)
    spout = s3d.at(s3d.material(s3d.box("pour_spout_lip", 30, 120, 12), *TRAY), x=-205, z=2)
    parts = [tray, spout]

    # Chunky >=10 mm brushed_steel perimeter basket rails (posts stop cleanly under top rails)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"rail_post_{sx}_{sy}", 12, 12, 86), *STEEL),
                    x=10 + sx * 190,
                    y=sy * 140,
                    z=16,
                )
            )
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_f", 392, 12, 12), *STEEL), x=10, y=-140, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_b", 392, 12, 12), *STEEL), x=10, y=140, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_l", 12, 268, 12), *STEEL), x=-180, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top_r", 12, 268, 12), *STEEL), x=200, z=100))

    # 4 ceramic vertical plates leaning in slots
    with s3d.facets(12):
        for i in range(4):
            px = -140 + i * 42
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"drying_plate_{i}", 150, 12), *CERAMIC),
                x=px,
                y=10,
                z=90,
                ry=90,
            )
            parts.append(plate)

    # 2 inverted ceramic mugs on pegs
    with s3d.facets(8):
        for i, mx in enumerate((60, 145)):
            mug = s3d.at(
                s3d.material(s3d.cylinder(f"drying_mug_{i}", 72, 82), *CERAMIC),
                x=mx,
                y=-75,
                z=16,
            )
            parts.append(mug)

        # Side utensil cup holding chunky cutlery (top at z=195)
        cup = s3d.at(
            s3d.material(s3d.cylinder("utensil_cup", 76, 110), *TRAY),
            x=140,
            y=75,
            z=16,
        )
        parts.append(cup)

    parts.append(s3d.at(s3d.material(s3d.box("cutlery_spoon", 12, 12, 175), *STEEL), x=130, y=75, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("cutlery_fork", 12, 12, 165), *STEEL), x=150, y=75, z=20))

    return s3d.assembly("kit_dish_drying_rack", *parts)
