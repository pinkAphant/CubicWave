"""Dungeon Floor Spike Trap Plate 1040x1040x320 mm seated at z=0: recessed rock pressure frame pierced by nine sharp conical steel floor spikes."""
import sand3d as s3d

FRAME = ("rock", "#5A5E64")
SPIKE = ("steel", "#8C96A0")


def build():
    parts = []
    # Recessed stone pressure frame (1040 x 1040 x 120)
    frame = s3d.at(s3d.material(s3d.box("trap_frame", 1040, 1040, 120), *FRAME), z=0)
    parts.append(frame)

    # Nine sharp conical steel floor spikes (3x3 grid)
    with s3d.facets(6):
        for sx in (-320, 0, 320):
            for sy in (-320, 0, 320):
                parts.append(s3d.at(s3d.material(s3d.cone(f"spike_{sx}_{sy}", 110, 200, d2=0), *SPIKE), x=sx, y=sy, z=120))

    return s3d.assembly("crypt_floor_spike_trap", *parts)
