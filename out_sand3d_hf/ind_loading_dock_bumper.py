"""Matched pair of heavy laminated rubber warehouse loading-dock bumpers."""
import sand3d as s3d

RUBBER = ("rubber", "#1C1E22")
STEEL = ("brushed_steel", "#8C949C")


def build():
    parts = []

    # Continuous galvanized steel wall mounting channel (1200 x 16 x 120 mm)
    wall_rail = s3d.at(
        s3d.material(s3d.box("wall_mounting_channel", 1200, 16, 120), *STEEL),
        x=0,
        y=62,
        z=200,
    )
    parts.append(wall_rail)

    for sx in (-1, 1):
        cx = sx * 460
        back_plate = s3d.at(
            s3d.material(s3d.box(f"steel_backing_{sx}", 280, 16, 520), *STEEL),
            x=cx,
            y=52,
            z=0,
        )
        bumper = s3d.at(
            s3d.material(s3d.box(f"rubber_bumper_{sx}", 240, 118, 496), *RUBBER),
            x=cx,
            y=-11,
            z=12,
        )
        parts.extend([back_plate, bumper])

        for side in (-1, 1):
            angle = s3d.at(
                s3d.material(s3d.box(f"angle_iron_{sx}_{side}", 18, 80, 512), *STEEL),
                x=cx + side * 129,
                y=14,
                z=4,
            )
            parts.append(angle)
            for bz in (65, 260, 455):
                bolt = s3d.at(
                    s3d.material(s3d.box(f"anchor_bolt_{sx}_{side}_{bz}", 14, 14, 18), *STEEL),
                    x=cx + side * 124,
                    y=36,
                    z=bz,
                )
                parts.append(bolt)

    return s3d.assembly("ind_loading_dock_bumper", *parts)
