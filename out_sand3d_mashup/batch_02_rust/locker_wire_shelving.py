"""Four-tier industrial salvage metal storage rack for loot boxes 1420x640x1920 mm."""
import sand3d as s3d

FRAME = ("steel", "#40464C")
SHELF = ("painted_metal", "#68727A")
RUST = ("painted_metal", "#82442C")


def build():
    parts = []
    for sx in (-670, 670):
        for sy in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 54, 54, 1920), *FRAME), x=sx, y=sy, z=0))
    for sz in (140, 680, 1220, 1780):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{sz}", 1400, 620, 44), *SHELF), z=sz))
    return s3d.assembly("locker_wire_shelving", *parts)
