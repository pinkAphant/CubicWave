"""4-pack ignition spark plug retail box with two loose spark plugs on blister card."""
import sand3d as s3d

RED = ("plastic", "#D6342C")
WHITE = ("plastic", "#F2F2EC")
CERAMIC = ("ceramic", "#F4F4EE")
STEEL = ("brushed_steel", "#A9B0B8")
BRASS = ("brass", "#D4A446")


def _spark_plug(idx, cx, cy):
    with s3d.facets(6):
        thread = s3d.at(s3d.material(s3d.cylinder(f"plug_{idx}_thread", 16, 18), *STEEL), x=cx, y=cy, z=10)
        hex_nut = s3d.at(s3d.material(s3d.cylinder(f"plug_{idx}_hex_nut", 24, 16), *STEEL), x=cx, y=cy, z=28)
        insulator = s3d.at(s3d.material(s3d.cylinder(f"plug_{idx}_ceramic", 16, 36), *CERAMIC), x=cx, y=cy, z=44)
        terminal = s3d.at(s3d.material(s3d.cylinder(f"plug_{idx}_brass_tip", 10, 12), *BRASS), x=cx, y=cy, z=80)
    return [thread, hex_nut, insulator, terminal]


def build():
    # Shared retail blister tray card at z=0..10 connects carton and loose plugs
    blister_card = s3d.at(s3d.material(s3d.box("retail_blister_card", 180, 120, 10), *WHITE), z=0)
    box_lower = s3d.at(s3d.material(s3d.box("retail_box_lower", 120, 70, 48), *RED), x=-30, y=-25, z=10)
    box_upper = s3d.at(s3d.material(s3d.box("retail_box_upper", 120, 70, 32), *WHITE), x=-30, y=-25, z=58)
    header_tab = s3d.at(s3d.material(s3d.box("retail_box_tab", 48, 12, 10), *RED), x=-30, y=-25, z=90)

    parts = [blister_card, box_lower, box_upper, header_tab]
    parts.extend(_spark_plug(1, 54, 18))
    parts.extend(_spark_plug(2, 76, 46))

    return s3d.assembly("garage_spark_plug_box", *parts)
