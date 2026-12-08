"""Stylized low-poly midway ticket-roll pedestal with dual brass dispensers."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
BRASS = ("brass", "#D4A83A")
TICKET = ("plastic", "#F4F0E6")

WIDTH = 620
DEPTH = 620
HEIGHT = 1280


def build():
    parts = []
    # Cast steel pedestal (620 x 620 x 920)
    base_plate = s3d.at(s3d.material(s3d.box("pedestal_base", WIDTH, DEPTH, 60), *STEEL), z=0)
    column = s3d.at(s3d.material(s3d.box("pedestal_column", 340, 340, 860), *STEEL), z=60)
    parts.extend([base_plate, column])

    # Top console (z=920..1040)
    console = s3d.at(s3d.material(s3d.box("ticket_console", 560, 320, 120), *STEEL), z=920)
    parts.append(console)

    # Sloped tear-off lip (z=1040..1120)
    lip = s3d.at(s3d.material(s3d.box("tear_off_lip", 560, 120, 80), *BRASS), y=-180, z=1040)
    parts.append(lip)

    # Dual brass ticket-roll dispensers (z=1040..1280)
    with s3d.facets(12):
        for side, rx in [("left", -160), ("right", 160)]:
            roll = s3d.at(
                s3d.material(s3d.cylinder(f"ticket_roll_{side}", 140, 240), *BRASS),
                x=rx,
                y=40,
                z=1040,
            )
            parts.append(roll)

    return s3d.assembly("ev_midway_signage_ticket_roll_pedestal", *parts)
