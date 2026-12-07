"""wall_alley_service — poured concrete back-alley utility wall (3000 x 300 x 3000).

Concrete core with boolean-cut exhaust vent recess housing angled steel louver
slats, projecting utility breaker cabinet to Y = -200, and galvanized conduit pipes.
"""
import sand3d as s3d

W, H, CORE_T = 3000, 3000, 200

CONCRETE = ("concrete", "#8c8b85")
BREAKER_GRAY = ("painted_metal", "#5a636c")
STEEL_GALV = ("steel", "#788088")

PIECE_META = {
    "no_collider": ["conduit_pipes", "vent_louvers"],
}


def build():
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", W, CORE_T, H), y=0, z=0),
        *CONCRETE,
    )
    # Overshoot -Y face (-100) cleanly with cutter Y in [-110, -30]
    vent_cut = s3d.at(s3d.box("vent_cut", 700, 80, 700), x=-650, y=-70, z=1750, anchor="center")
    core_wall = s3d.cut(core_wall, vent_cut)

    breaker_box = s3d.material(
        s3d.at(s3d.box("breaker_box", 520, 100, 800), x=650, y=-150, z=1200),
        *BREAKER_GRAY,
    )

    pipes = [
        s3d.material(
            s3d.at(s3d.cylinder("conduit_pipes", 40, 2900), x=cx, y=-130, z=100),
            *STEEL_GALV,
        )
        for cx in (-120, 1040, 1140)
    ]
    conduit_pipes = s3d.join(pipes[0], *pipes[1:])

    slats = [
        s3d.material(
            s3d.at(
                s3d.box("vent_louvers", 680, 44, 14),
                x=-650,
                y=-65,
                z=1490 + i * 100,
                rx=-28,
                anchor="center",
            ),
            *STEEL_GALV,
        )
        for i in range(6)
    ]
    vent_louvers = s3d.join(slats[0], *slats[1:])

    return s3d.assembly(
        "wall_alley_service",
        core_wall,
        breaker_box,
        conduit_pipes,
        vent_louvers,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_alley_service_3x3.glb")
