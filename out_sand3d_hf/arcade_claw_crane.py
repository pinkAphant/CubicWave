"""Illuminated arcade plushie claw crane machine with gantry claw and neon crown."""
import sand3d as s3d

MAGENTA = ("painted_metal", "#C92A7A")
CYAN = ("painted_metal", "#1EA8D8")
STEEL = ("steel", "#22252A")
GLASS = ("glass", "#E4F4F8")
ALU = ("aluminium", "#C8D0D8")
CHROME = ("chrome", "#DCE2E8")
NEON = ("light", "#FFE45E")
RED = ("plastic", "#D6342C")
VELVET_1 = ("velvet", "#E86A92")
VELVET_2 = ("velvet", "#52B8E8")
VELVET_3 = ("velvet", "#F2C448")


def build():
    floor = s3d.at(s3d.material(s3d.box("base_floor", 820, 740, 40), *MAGENTA), y=50, z=0)
    back = s3d.at(s3d.material(s3d.box("base_back", 812, 40, 766), *MAGENTA), y=396, z=40)
    wall_l = s3d.at(s3d.material(s3d.box("base_wall_l", 40, 692, 766), *CYAN), x=-386, y=30, z=40)
    wall_r = s3d.at(s3d.material(s3d.box("base_wall_r", 40, 692, 766), *CYAN), x=386, y=30, z=40)
    deck = s3d.at(s3d.material(s3d.box("showcase_deck", 820, 740, 44), *MAGENTA), y=50, z=800)
    div_v = s3d.at(s3d.material(s3d.box("front_bay_divider", 32, 40, 760), *MAGENTA), x=20, y=-300, z=40)

    ctrl_shelf = s3d.at(s3d.material(s3d.box("control_shelf", 780, 120, 72), *CYAN), y=-360, z=740)
    joy_shaft = s3d.at(s3d.material(s3d.box("claw_joystick_shaft", 18, 18, 54), *CHROME), x=-140, y=-370, z=812)
    joy_ball = s3d.at(s3d.material(s3d.box("claw_joystick_ball", 38, 38, 38), *RED), x=-140, y=-370, z=860)
    drop_btn = s3d.at(s3d.material(s3d.box("claw_drop_button", 48, 48, 20), *RED), x=80, y=-370, z=812)

    parts = [floor, back, wall_l, wall_r, deck, div_v, ctrl_shelf, joy_shaft, joy_ball, drop_btn]

    coin_door = s3d.at(s3d.material(s3d.box("coin_service_door_panel", 320, 24, 620), *STEEL), x=210, y=-300, z=60)
    s3d.joint("coin_service_door", coin_door, on=s3d.bbox(div_v, "+X-Z"), kind="revolute", axis="-Z", range=(0, 105))

    prize_flap = s3d.at(s3d.material(s3d.box("prize_chute_flap_glass", 320, 16, 300), *GLASS), x=-190, y=-300, z=340)
    s3d.joint("prize_chute_flap", prize_flap, on=s3d.bbox(deck, "-Y-Z"), kind="revolute", axis="X", range=(-70, 0))

    for name, px, py in [
        ("up_fl", -385, -295),
        ("up_fr", 385, -295),
        ("up_bl", -385, 395),
        ("up_br", 385, 395),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 50, 50, 920), *CYAN), x=px, y=py, z=840))

    glass_f = s3d.at(s3d.material(s3d.box("glass_front", 720, 12, 900), *GLASS), y=-295, z=850)
    glass_b = s3d.at(s3d.material(s3d.box("glass_back", 720, 12, 900), *GLASS), y=395, z=850)
    glass_l = s3d.at(s3d.material(s3d.box("glass_left", 12, 640, 900), *GLASS), x=-385, y=50, z=850)
    glass_r = s3d.at(s3d.material(s3d.box("glass_right", 12, 640, 900), *GLASS), x=385, y=50, z=850)
    parts.extend([glass_f, glass_b, glass_l, glass_r])

    with s3d.facets(8):
        for i, (mat, px, py) in enumerate([
            (VELVET_1, -180, 0),
            (VELVET_2, 0, 120),
            (VELVET_3, 180, -40),
            (VELVET_1, 140, 180),
            (VELVET_2, -160, 180),
        ]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"plushie_{i}", 180), *mat), x=px, y=py, z=840))

    gantry_x = s3d.at(s3d.material(s3d.box("gantry_rail_x", 760, 32, 32), *ALU), y=50, z=1700)
    gantry_y = s3d.at(s3d.material(s3d.box("gantry_rail_y", 32, 640, 32), *ALU), x=-60, y=50, z=1668)
    claw_cord = s3d.at(s3d.material(s3d.box("claw_cord", 16, 16, 280), *CHROME), x=-60, y=50, z=1388)
    claw_hub = s3d.at(s3d.material(s3d.box("claw_hub", 48, 48, 36), *CHROME), x=-60, y=50, z=1352)
    claw_p1 = s3d.at(s3d.material(s3d.box("claw_prong_1", 16, 36, 90), *CHROME), x=-60, y=34, z=1280, rx=16)
    claw_p2 = s3d.at(s3d.material(s3d.box("claw_prong_2", 16, 36, 90), *CHROME), x=-60, y=66, z=1280, rx=-16)
    parts.extend([gantry_x, gantry_y, claw_cord, claw_hub, claw_p1, claw_p2])

    crown = s3d.at(s3d.material(s3d.box("arcade_crown_topper", 820, 740, 180), *MAGENTA), y=50, z=1760)
    neon_sign = s3d.at(s3d.material(s3d.box("neon_crown_sign", 740, 20, 120), *NEON), y=-316, z=1790)
    parts.extend([crown, neon_sign])

    return s3d.assembly("arcade_claw_crane", *parts, coin_door, prize_flap)
