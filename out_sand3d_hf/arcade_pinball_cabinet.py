"""Classic wide-body arcade pinball machine with coin_door and plunger_slide."""
import sand3d as s3d

COBALT = ("painted_metal", "#22387A")
GOLD = ("painted_metal", "#E8B422")
CHROME = ("chrome", "#C8D0D6")
GLASS = ("glass", "#E2F2F6")
AMBER = ("light", "#FFAA2B")
MARQUEE = ("light", "#FF4E8A")
BLACK_STEEL = ("painted_metal", "#22252A")


def build():
    parts = []
    # Four tall bolted chrome steel legs (720 mm wide, z=0..780)
    for sx in (-338, 338):
        for sy in (-600, 580):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 780), *CHROME), x=sx, y=sy, z=0))

    # Hollowed cobalt playfield cabinet (z=760..1040, y=-620..+660)
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_floor", 648, 1208, 30), *COBALT), y=20, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_side_l", 28, 1280, 280), *COBALT), x=-338, y=20, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_side_r", 28, 1280, 280), *COBALT), x=338, y=20, z=760))
    front_wall = s3d.at(s3d.material(s3d.box("cabinet_front", 648, 36, 260), *COBALT), y=-602, z=760)
    rear_wall = s3d.at(s3d.material(s3d.box("cabinet_rear", 648, 36, 280), *COBALT), y=642, z=760)
    parts.extend([front_wall, rear_wall])

    # Playfield deck (w=660 overlapping side walls), bumper cones, ramps, twin flippers, glowing amber targets
    parts.append(s3d.at(s3d.material(s3d.box("playfield_deck", 660, 1180, 24), *COBALT), y=20, z=830))
    with s3d.facets(8):
        for idx, (bx, by) in enumerate(((-120, 180), (120, 180), (0, 320)), 1):
            parts.append(s3d.at(s3d.material(s3d.cone(f"bumper_{idx}", 76, 68, d2=40), *GOLD), x=bx, y=by, z=846))
    parts.append(s3d.at(s3d.material(s3d.box("ramp_left", 76, 440, 20), *GOLD), x=-210, y=140, z=870, rx=8))
    parts.append(s3d.at(s3d.material(s3d.box("ramp_right", 76, 440, 20), *GOLD), x=210, y=140, z=870, rx=8))
    parts.append(s3d.at(s3d.material(s3d.box("flipper_left", 110, 24, 24), *GOLD), x=-90, y=-420, z=846, rz=-24))
    parts.append(s3d.at(s3d.material(s3d.box("flipper_right", 110, 24, 24), *GOLD), x=90, y=-420, z=846, rz=24))
    for i, tx in enumerate((-180, 0, 180), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"amber_target_{i}", 44, 20, 44), *AMBER), x=tx, y=420, z=846))

    # Clear playfield glass sheet ("glass" in name)
    parts.append(s3d.at(s3d.material(s3d.box("playfield_glass", 660, 1200, 10), *GLASS), y=20, z=996))

    # Side flipper buttons (flush on outer faces x=+-360 -> 720 mm)
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flipper_btn_l", 34, 16), *GOLD), x=-360, y=-480, z=890, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flipper_btn_r", 34, 16), *GOLD), x=344, y=-480, z=890, ry=90))

    # Spring-loaded chrome plunger on `plunger_slide` (reaches y=-680 -> 1340 mm total Y)
    with s3d.facets(6):
        plunger = s3d.at(s3d.material(s3d.cylinder("chrome_plunger", 26, 64), *CHROME), x=240, y=-616, z=880, rx=90)
        parts.append(s3d.joint("plunger_slide", plunger, on=s3d.bbox(front_wall, "-Y"), kind="prismatic", axis="-Y", range=(0, 80)))

    # Hinged front black steel coin door on `coin_door`
    door_panel = s3d.at(s3d.material(s3d.box("coin_door_panel", 280, 20, 200), *BLACK_STEEL), x=-60, y=-626, z=780)
    coin_slot = s3d.at(s3d.material(s3d.box("coin_slot_plate", 120, 14, 100), *GOLD), x=-60, y=-638, z=830)
    coin_group = s3d.group("coin_door_group", door_panel, coin_slot)
    parts.append(s3d.joint("coin_door", coin_group, on=s3d.bbox(front_wall, "+X-Y"), kind="revolute", axis="-Z", range=(0, 105)))

    # Tall rear backbox (z=1040..1880, y=340..660 -> total Y = 1340 mm)
    parts.append(s3d.at(s3d.material(s3d.box("backbox_housing", 704, 320, 840), *COBALT), y=500, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("backglass_marquee", 640, 16, 500), *MARQUEE), y=336, z=1330))
    parts.append(s3d.at(s3d.material(s3d.box("led_score_bar", 560, 16, 120), *AMBER), y=336, z=1140))

    return s3d.assembly("arcade_pinball_cabinet", *parts)
