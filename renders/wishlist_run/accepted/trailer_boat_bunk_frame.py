"""Galvanized Y-frame boat-bunk trailer with carpeted hull bunks and winch post."""
import sand3d as s3d

STEEL = ("steel", "#9AA2AA")
OAK = ("oak", "#6E5438")
RUBBER = ("rubber", "#222428")
TIRE = ("rubber", "#1B1D20")

WHEEL_D = 480
AXLE_Z = WHEEL_D // 2
FRAME_Z = 320


def build():
    parts = []
    # Single axle wheels seated at z=0
    with s3d.facets(12):
        for side, wx in [("left", -1020), ("right", 1020)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{side}", WHEEL_D, 180), *TIRE), x=wx - 90, y=200, z=AXLE_Z, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_{side}", 260, 196), *STEEL), x=wx - 98, y=200, z=AXLE_Z, ry=90))

    # Y-frame tongue and crossmembers
    parts.append(s3d.at(s3d.material(s3d.box("spine_beam", 90, 5600, 90), *STEEL), y=0, z=FRAME_Z))
    parts.append(s3d.at(s3d.material(s3d.box("tongue_left", 70, 1400, 70), *STEEL), x=-320, y=-2200, z=FRAME_Z + 20, rz=-18))
    parts.append(s3d.at(s3d.material(s3d.box("tongue_right", 70, 1400, 70), *STEEL), x=320, y=-2200, z=FRAME_Z + 20, rz=18))
    parts.append(s3d.at(s3d.material(s3d.box("axle_beam", 2040, 80, 80), *STEEL), y=200, z=AXLE_Z))

    # Carpeted oak hull bunks
    for side, bx in [("left", -620), ("right", 620)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"bunk_{side}", 140, 3200, 120), *OAK), x=bx, y=200, z=FRAME_Z + 90))

    # Front winch post and rubber bow roller
    parts.append(s3d.at(s3d.material(s3d.box("winch_post", 120, 120, 540), *STEEL), y=-2780, z=FRAME_Z))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bow_roller", 110, 240), *RUBBER), x=-120, y=-2780, z=FRAME_Z + 420, ry=90))

    return s3d.assembly("trailer_boat_bunk_frame", *parts)
