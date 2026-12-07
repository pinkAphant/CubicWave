"""C12 3 m straight powered warehouse belt conveyor segment with yellow guide rails."""
import sand3d as s3d

GREY = ("painted_metal", "#5C646C")
YELLOW = ("painted_metal", "#E8B422")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    for i, lx in enumerate((-1300, 0, 1300)):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_f_{i}", 56, 56, 720), *GREY), x=lx, y=-362, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_b_{i}", 56, 56, 720), *GREY), x=lx, y=362, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_cross_{i}", 44, 668, 44), *GREY), x=lx, z=320))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_top_{i}", 44, 668, 44), *GREY), x=lx, z=676))

    rail_f = s3d.at(s3d.material(s3d.box("yellow_rail_f", 3000, 48, 120), *YELLOW), y=-386, z=720)
    rail_b = s3d.at(s3d.material(s3d.box("yellow_rail_b", 3000, 48, 120), *YELLOW), y=386, z=720)

    belt = s3d.at(s3d.material(s3d.box("rubber_conveyor_belt", 2890, 724, 90), *RUBBER), z=730)
    parts.extend([rail_f, rail_b, belt])

    with s3d.facets(12):
        drum_l = s3d.at(s3d.material(s3d.cylinder("drive_drum_l", 110, 716), *CHROME), x=-1445, y=358, z=775, rx=90)
        drum_r = s3d.at(s3d.material(s3d.cylinder("drive_drum_r", 110, 716), *CHROME), x=1445, y=358, z=775, rx=90)
        motor = s3d.at(s3d.material(s3d.cylinder("underslung_drive_motor", 160, 260), *GREY), x=-400, y=130, z=650, rx=90)
        parts.extend([drum_l, drum_r, motor])

    return s3d.assembly("ind_conveyor_straight_3m", *parts)
