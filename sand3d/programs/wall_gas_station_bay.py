"""wall_gas_station_bay — porcelain-enamel gas station wall with retro stripes (3000 x 220 x 3000).

Dark steel kick plinth, crisp white porcelain core with boolean-cut corner
service window, recessed cyan glass pane with slim frame, and crimson/cobalt stripes.
"""
import sand3d as s3d

W, H, CORE_T = 3000, 3000, 200
PLINTH_H = 160

PORCELAIN = ("ceramic", "#f5f6f7")
GLASS = ("glass", "#7cc9f0")
STRIPE_RED = ("glossy_plastic", "#e02430")
STRIPE_BLUE = ("glossy_plastic", "#1464e6")
PLINTH_DARK = ("painted_metal", "#2a313d")

PIECE_META = {
    "no_collider": ["stripe_red", "stripe_blue"],
}


def build():
    # Plinth occupies Z in [0, 160] cleanly beneath core_wall [160, 3000]
    plinth = s3d.material(
        s3d.at(s3d.box("plinth", W, 210, PLINTH_H), y=-5, z=0),
        *PLINTH_DARK,
    )
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", W, CORE_T, H - PLINTH_H), y=0, z=PLINTH_H),
        *PORCELAIN,
    )
    win_cut = s3d.at(s3d.box("win_cut", 900, 220, 1000), x=450, y=0, z=1050)
    core_wall = s3d.cut(core_wall, win_cut)

    window_frame = s3d.cut(
        s3d.material(
            s3d.at(s3d.box("window_frame", 900, 32, 1000), x=450, y=20, z=1050),
            *PLINTH_DARK,
        ),
        s3d.at(s3d.box("frame_hole", 880, 48, 980), x=450, y=20, z=1060),
    )

    service_glass = s3d.material(
        s3d.at(s3d.box("service_glass", 880, 16, 980), x=450, y=20, z=1060),
        *GLASS,
        opacity=0.45,
    )

    stripe_red = s3d.material(
        s3d.at(s3d.box("stripe_red", W, 20, 260), y=-110, z=2400),
        *STRIPE_RED,
    )
    stripe_blue = s3d.material(
        s3d.at(s3d.box("stripe_blue", W, 20, 160), y=-110, z=2210),
        *STRIPE_BLUE,
    )

    return s3d.assembly(
        "wall_gas_station_bay",
        plinth,
        core_wall,
        window_frame,
        service_glass,
        stripe_red,
        stripe_blue,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_gas_station_bay_3x3.glb")
