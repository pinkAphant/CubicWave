"""Classic acoustic walnut upright piano standing at z=0 (1480x620x1240mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5C391E")
BRASS = ("brass", "#DFB24C")
WHITE_KEY = ("glossy_plastic", "#F4F3EE")
BLACK_KEY = ("plastic", "#1E2025")


def build():
    # Tall paneled body (1480x380x1240 at y=+120, z=0)
    body = s3d.at(s3d.material(s3d.chamfer(s3d.box("upright_piano_body", 1480, 380, 1240), 6), *WALNUT), x=0, y=120, z=0)
    keybed = s3d.at(s3d.material(s3d.box("piano_keybed", 1480, 260, 80), *WALNUT), x=0, y=-180, z=660)
    leg_l = s3d.at(s3d.material(s3d.box("console_leg_l", 90, 90, 660), *WALNUT), x=-680, y=-240, z=0)
    leg_r = s3d.at(s3d.material(s3d.box("console_leg_r", 90, 90, 660), *WALNUT), x=680, y=-240, z=0)

    # 3 angled brass foot pedals recessed in bottom rail
    pedals = [
        s3d.at(s3d.material(s3d.box(f"brass_pedal_{i+1}", 26, 70, 18), *BRASS), x=-80 + i * 80, y=-80, z=24)
        for i in range(3)
    ]

    # Stepped white and black 88-key grouped key blocks
    white_keys = s3d.at(s3d.material(s3d.box("keyboard_white", 1360, 180, 36), *WHITE_KEY), x=0, y=-200, z=740)
    black_keys = s3d.at(s3d.material(s3d.box("keyboard_black", 1300, 100, 22), *BLACK_KEY), x=0, y=-160, z=774)
    music_ledge = s3d.at(s3d.material(s3d.box("music_ledge", 760, 56, 24), *WALNUT), x=0, y=-85, z=980)

    # Hinged walnut key-cover fallboard
    fallboard = s3d.at(s3d.material(s3d.box("fallboard_cover", 1360, 28, 110), *WALNUT), x=0, y=-294, z=745)
    s3d.joint("fallboard_hinge", fallboard, on=s3d.bbox(body, "-Y+Z"), kind="revolute", axis="X", range=(0, 95))

    return s3d.assembly(
        "inst_piano_upright",
        body,
        keybed,
        leg_l,
        leg_r,
        *pedals,
        white_keys,
        black_keys,
        music_ledge,
        fallboard,
    )
