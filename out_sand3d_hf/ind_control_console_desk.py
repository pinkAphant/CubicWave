"""Industrial factory-floor sloped PLC operator control console desk."""
import sand3d as s3d

PUTTY = ("painted_metal", "#889098")
DARK_STEEL = ("steel", "#363C44")
SCREEN_GREEN = ("light", "#38E874")
AMBER = ("light", "#FFAA2B")
RED = ("painted_metal", "#D6342C")
YELLOW = ("painted_metal", "#E8B820")
BLACK = ("rubber", "#1E2024")


def build():
    floor = s3d.at(s3d.material(s3d.box("console_floor", 1240, 780, 24), *PUTTY), z=0)
    back = s3d.at(s3d.material(s3d.box("console_back", 1240, 24, 816), *PUTTY), y=378, z=24)
    wall_l = s3d.at(s3d.material(s3d.box("console_wall_l", 24, 756, 816), *PUTTY), x=-608, y=-12, z=24)
    wall_r = s3d.at(s3d.material(s3d.box("console_wall_r", 24, 756, 816), *PUTTY), x=608, y=-12, z=24)
    desk_deck = s3d.at(s3d.material(s3d.box("console_desk_deck", 1240, 780, 28), *PUTTY), z=840)

    turret_base = s3d.at(s3d.material(s3d.box("turret_housing", 1220, 440, 240), *PUTTY), y=160, z=868)
    turret_cap = s3d.at(s3d.material(s3d.box("turret_top_cap", 1220, 320, 52), *PUTTY), y=220, z=1108)

    # Group faceplate + screen + amber bar before rotating so they stay flush
    fp_raw = s3d.at(s3d.material(s3d.box("control_faceplate", 1180, 24, 240), *DARK_STEEL), z=0)
    scr_raw = s3d.at(s3d.material(s3d.box("telemetry_screen", 420, 20, 170), *SCREEN_GREEN), x=-240, y=-12, z=35)
    amb_raw = s3d.at(s3d.material(s3d.box("telemetry_amber_bar", 120, 18, 28), *AMBER), x=-240, y=-20, z=140)
    panel_group = s3d.at(s3d.group("sloped_panel_group", fp_raw, scr_raw, amb_raw), y=-50, z=890, rx=22)

    parts = [floor, back, wall_l, wall_r, desk_deck, turret_base, turret_cap, panel_group]

    with s3d.facets(8):
        for side, jx in [("left", 140), ("right", 280)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"joystick_boot_{side}", 44, 18), *BLACK), x=jx, y=-180, z=868))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"joystick_shaft_{side}", 14, 78), *DARK_STEEL), x=jx, y=-180, z=886))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"joystick_ball_{side}", 32), *BLACK), x=jx, y=-180, z=956))

        estop_collar = s3d.at(s3d.material(s3d.cylinder("estop_yellow_collar", 68, 16), *YELLOW), x=460, y=-180, z=868)
        estop_stem = s3d.at(s3d.material(s3d.cylinder("estop_stem", 24, 24), *BLACK), x=460, y=-180, z=884)
        estop_btn = s3d.at(s3d.material(s3d.cylinder("estop_mushroom", 54, 22), *RED), x=460, y=-180, z=904)
        start_btn = s3d.at(s3d.material(s3d.cylinder("start_pushbutton", 32, 16), *SCREEN_GREEN), x=380, y=-260, z=868)
        stop_btn = s3d.at(s3d.material(s3d.cylinder("stop_pushbutton", 32, 16), *RED), x=440, y=-260, z=868)
        parts.extend([estop_collar, estop_stem, estop_btn, start_btn, stop_btn])

    door_panel = s3d.at(s3d.material(s3d.box("service_door_panel", 1180, 20, 796), *PUTTY), y=-372, z=32)
    door_latch = s3d.at(s3d.material(s3d.box("service_door_latch", 24, 14, 68), *DARK_STEEL), x=520, y=-383, z=640)
    door_group = s3d.group("console_service_door_group", door_panel, door_latch)
    s3d.joint("console_service_door", door_group, on=s3d.bbox(wall_l, "-Y-Z"), kind="revolute", axis="-Z", range=(0, 105))

    return s3d.assembly("ind_control_console_desk", *parts, door_group)
