"""Twin-tank propane bulk tow trailer with brass manifold cage."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
TANK = ("painted_metal", "#E4E0D6")
BRASS = ("brass", "#C49A42")
RUBBER = ("rubber", "#1E2024")

FRAME_W = 1480
FRAME_L = 2450
FRAME_H = 120
WHEEL_D = 480
TANK_D = 420
TANK_L = 1420


def build():
    parts = []
    # Single-axle trailer frame at z=0..120
    rail_l = s3d.at(s3d.material(s3d.box("frame_rail_l", 60, FRAME_L, FRAME_H), *STEEL), x=-FRAME_W // 2 + 30, z=0)
    rail_r = s3d.at(s3d.material(s3d.box("frame_rail_r", 60, FRAME_L, FRAME_H), *STEEL), x=FRAME_W // 2 - 30, z=0)
    cross_f = s3d.at(s3d.material(s3d.box("frame_cross_f", FRAME_W - 120, 60, FRAME_H), *STEEL), y=FRAME_L // 2 - 30, z=0)
    cross_b = s3d.at(s3d.material(s3d.box("frame_cross_b", FRAME_W - 120, 60, FRAME_H), *STEEL), y=-FRAME_L // 2 + 30, z=0)
    cross_m = s3d.at(s3d.material(s3d.box("frame_cross_m", FRAME_W - 120, 60, FRAME_H), *STEEL), y=-200, z=0)
    parts.extend([rail_l, rail_r, cross_f, cross_b, cross_m])

    # Trailer tongue drawbar extending forward to y=+1625 (total Y=2450)
    tongue = s3d.at(s3d.material(s3d.box("tow_drawbar", 60, 420, 60), *STEEL), y=FRAME_L // 2 + 150, z=20)
    coupler = s3d.at(s3d.material(s3d.box("tow_coupler", 110, 140, 90), *STEEL), y=FRAME_L // 2 + 360, z=10)
    parts.extend([tongue, coupler])

    # Single-axle wheel on -X side (total X = -740..+740 = 1480 mm)
    with s3d.facets(12):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("trailer_wheel", WHEEL_D, 120), *RUBBER),
            x=-FRAME_W // 2,
            y=-200,
            z=WHEEL_D // 2,
            ry=90,
        )
        parts.append(wheel)

    # Two parallel horizontal rounded propane tanks (z=120..540)
    with s3d.facets(18):
        for side, tx in [("l", -340), ("r", 340)]:
            tank = s3d.at(
                s3d.material(s3d.cylinder(f"propane_tank_{side}", TANK_D, TANK_L), *TANK),
                x=tx,
                y=TANK_L // 2,
                z=120 + TANK_D // 2,
                rx=90,
            )
            parts.append(tank)

    # Rear brass manifold cage & valves (z=120..1380)
    for mx in (-340, 340):
        valve = s3d.at(s3d.material(s3d.box(f"tank_valve_{mx}", 80, 80, 120), *BRASS), x=mx, y=-TANK_L // 2 - 20, z=330)
        parts.append(valve)

    manifold_bar = s3d.at(s3d.material(s3d.box("manifold_header", 820, 60, 60), *BRASS), y=-TANK_L // 2 - 20, z=420)
    cage_post_l = s3d.at(s3d.material(s3d.box("cage_post_l", 40, 40, 840), *STEEL), x=-410, y=-TANK_L // 2 - 20, z=120)
    cage_post_r = s3d.at(s3d.material(s3d.box("cage_post_r", 40, 40, 840), *STEEL), x=410, y=-TANK_L // 2 - 20, z=120)
    cage_top = s3d.at(s3d.material(s3d.box("cage_top_rail", 860, 40, 40), *STEEL), y=-TANK_L // 2 - 20, z=960)
    parts.extend([manifold_bar, cage_post_l, cage_post_r, cage_top])

    return s3d.assembly("generator_propane_tow_trailer", *parts)
