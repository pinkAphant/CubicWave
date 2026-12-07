"""Heavy 2-tier tubular steel garage tire rack loaded with 8 automotive tires."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E2AE22")
GREY = ("painted_metal", "#3A4048")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Left & right A-end upright frames at x=-880 and x=+880 (total X = 1800, Y = 580, Z = 1720)
    for side, fx in [("left", -880), ("right", 880)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_front", 40, 40, 1720), *YELLOW), x=fx, y=-270, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_back", 40, 40, 1720), *YELLOW), x=fx, y=270, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_bot", 40, 500, 40), *GREY), x=fx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_t1", 40, 500, 36), *GREY), x=fx, y=0, z=320))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_t2", 40, 500, 36), *GREY), x=fx, y=0, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{side}_top", 40, 500, 40), *GREY), x=fx, y=0, z=1680))

    # Twin horizontal cradle bars at z=320 and z=1040 (spanning x=-860..+860, welded to end frames)
    for tier, bz in [("lower", 320), ("upper", 1040)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_{tier}_front", 1720, 36, 36), *GREY), y=-170, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_{tier}_back", 1720, 36, 36), *GREY), y=170, z=bz))

    # 8 faceted matte-black rubber tires (d=560 <= 580 mm, width=210 mm, ry=90)
    with s3d.facets(12):
        for tier, tz in [("lower", 580), ("upper", 1300)]:
            for i, tx in enumerate((-765, -325, 115, 555)):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.tube(f"tire_{tier}_{i}", 560, 350, 210), *RUBBER),
                        x=tx, z=tz, ry=90,
                    )
                )

    return s3d.assembly("garage_tire_rack_floor", *parts)
