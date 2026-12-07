"""Fast-casual diner waste and tray-return cabinet with stacked trays, push flap, and bin door."""
import sand3d as s3d

OAK = ("oak", "#B6864E")
STEEL = ("brushed_steel", "#C4CCD2")
TRAY_BROWN = ("plastic", "#6B442A")


def build():
    floor = s3d.at(s3d.material(s3d.box("cabinet_floor", 580, 560, 24), *OAK), z=0)
    back = s3d.at(s3d.material(s3d.box("cabinet_back", 580, 24, 972), *OAK), y=268, z=24)
    wall_l = s3d.at(s3d.material(s3d.box("cabinet_wall_l", 24, 536, 972), *OAK), x=-278, y=-12, z=24)
    wall_r = s3d.at(s3d.material(s3d.box("cabinet_wall_r", 24, 536, 972), *OAK), x=278, y=-12, z=24)
    top_deck = s3d.at(s3d.material(s3d.box("cabinet_top_deck", 580, 560, 24), *OAK), z=996)
    mid_rail = s3d.at(s3d.material(s3d.box("front_mid_rail", 532, 24, 36), *OAK), y=-262, z=660)

    rim_b = s3d.at(s3d.material(s3d.box("tray_rim_back", 580, 24, 120), *OAK), y=268, z=1020)
    rim_l = s3d.at(s3d.material(s3d.box("tray_rim_left", 24, 536, 120), *OAK), x=-278, y=-12, z=1020)
    rim_r = s3d.at(s3d.material(s3d.box("tray_rim_right", 24, 536, 120), *OAK), x=278, y=-12, z=1020)

    parts = [floor, back, wall_l, wall_r, top_deck, mid_rail, rim_b, rim_l, rim_r]

    for i in range(4):
        tw = 460 - i * 8
        td = 360 - i * 8
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"cafeteria_tray_{i}", tw, td, 16), *TRAY_BROWN),
                y=-10, z=1020 + i * 16,
            )
        )

    flap = s3d.at(s3d.material(s3d.box("trash_push_flap", 520, 20, 286), *STEEL), y=-262, z=702)
    s3d.joint("trash_flap", flap, on=s3d.bbox(top_deck, "-Y-Z"), kind="revolute", axis="X", range=(-75, 0))

    door_panel = s3d.at(s3d.material(s3d.box("bin_door_panel", 520, 20, 628), *OAK), y=-262, z=28)
    door_pull = s3d.at(s3d.material(s3d.box("bin_door_pull", 16, 14, 110), *STEEL), x=220, y=-273, z=480)
    door_group = s3d.group("bin_door_group", door_panel, door_pull)
    s3d.joint("bin_door", door_group, on=s3d.bbox(wall_l, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("diner_tray_return_cabinet", *parts, flap, door_group)
