"""Single-rail motorcycle transport trailer with chock channel and tie-down loops."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
RUBBER = ("rubber", "#1E2024")
CHOCK = ("painted_metal", "#B8422A")

WHEEL_D = 480
WHEEL_W = 120
DECK_Z = 220


def build():
    parts = []
    # Twin rubber wheels seated at z=0
    with s3d.facets(10):
        for side, wx in [("left", -610), ("right", 610)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_wheel_{side}", WHEEL_D, WHEEL_W), *RUBBER),
                x=wx - WHEEL_W // 2,
                y=0,
                z=WHEEL_D // 2,
                ry=90,
            )
            parts.append(wheel)

    # Steel T-chassis main beam + twin side rails (z=220..280)
    main_beam = s3d.at(s3d.material(s3d.box("chassis_main_beam", 120, 2940, 60), *STEEL), x=0, y=0, z=DECK_Z)
    rail_l = s3d.at(s3d.material(s3d.box("chassis_rail_left", 60, 2940, 60), *STEEL), x=-420, y=0, z=DECK_Z)
    rail_r = s3d.at(s3d.material(s3d.box("chassis_rail_right", 60, 2940, 60), *STEEL), x=420, y=0, z=DECK_Z)
    parts.extend([main_beam, rail_l, rail_r])

    # Central wheel-chock channel (open-top U-channel)
    chock_base = s3d.at(s3d.material(s3d.box("chock_channel_base", 220, 1400, 20), *CHOCK), x=0, y=-200, z=280)
    chock_l = s3d.at(s3d.material(s3d.box("chock_channel_wall_l", 20, 1400, 120), *CHOCK), x=-100, y=-200, z=300)
    chock_r = s3d.at(s3d.material(s3d.box("chock_channel_wall_r", 20, 1400, 120), *CHOCK), x=100, y=-200, z=300)
    parts.extend([chock_base, chock_l, chock_r])

    # 4 tie-down loops along side rails
    for idx, ly in enumerate([-1050, -350, 350, 1050]):
        for side, lx in [("l", -420), ("r", 420)]:
            loop = s3d.at(
                s3d.material(s3d.box(f"tie_down_loop_{side}_{idx}", 40, 40, 80), *STEEL),
                x=lx,
                y=ly,
                z=280,
            )
            parts.append(loop)

    return s3d.assembly("trailer_motorcycle_rail_single", *parts)
