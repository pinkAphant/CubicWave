"""Race marshal checkered-flag pole on weighted base."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
ALU = ("aluminium", "#C4CCD2")
FABRIC_WHITE = ("fabric", "#EAE8E0")
FABRIC_BLACK = ("fabric", "#222428")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("weighted_base", 520, 60), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("staff", 44, 2080), *ALU), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("staff_finial", 60), *ALU), z=2080))

    # 4x4 checkered flag (480 x 480) built from 16 alternating tiles
    for row in range(4):
        for col in range(4):
            mat = FABRIC_BLACK if (row + col) % 2 == 0 else FABRIC_WHITE
            tx = 24 + col * 120
            ty = -12 + row * 12
            tz = 1620 + row * 120
            parts.append(s3d.at(s3d.material(s3d.box(f"flag_tile_{row}_{col}", 120, 10, 120), *mat), x=tx, y=ty, z=tz))

    return s3d.assembly("pit_lane_checkered_flag_stand", *parts)
