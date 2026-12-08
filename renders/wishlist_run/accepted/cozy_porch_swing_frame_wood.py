"""Freestanding cedar A-frame porch swing with slatted bench and cushions."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
CHROME = ("chrome", "#D8DEE6")
FABRIC = ("fabric", "#2E6B62")

W, D, H = 1850, 1280, 1780


def build():
    parts = []
    # Heavy oak A-frame side posts (x = +/-825)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_post_{sx}", 90, 90, 1680), *OAK), x=sx * 825, y=-480, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_post_{sx}", 90, 90, 1680), *OAK), x=sx * 825, y=480, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"top_rail_{sx}", 90, 1280, 100), *OAK), x=sx * 825, y=0, z=1680))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_skid_{sx}", 110, 1280, 60), *OAK), x=sx * 825, y=0, z=0))

    # Top crossbeam
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbeam", 1560, 110, 110), *OAK), y=0, z=1670))

    # Suspended slatted bench seat + backrest
    parts.append(s3d.at(s3d.material(s3d.box("swing_seat", 1420, 460, 44), *OAK), y=0, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("swing_backrest", 1420, 44, 420), *OAK), y=210, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion", 1360, 400, 70), *FABRIC), y=-10, z=464))

    # Chrome suspension chains (4 vertical links)
    with s3d.facets(6):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"chain_{sx}_{sy}", 16, 1190), *CHROME), x=sx * 620, y=sy * 180, z=460))

    return s3d.assembly("cozy_porch_swing_frame_wood", *parts)
