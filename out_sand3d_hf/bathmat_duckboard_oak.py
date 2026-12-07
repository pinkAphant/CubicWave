"""bathmat_duckboard_oak — 720x460x32 mm slatted oak duckboard bathmat with rubber feet."""
import sand3d as s3d

OAK = ("oak", "#A67846")
RUBBER = ("rubber", "#2A2D30")


def build():
    parts = []
    # three transverse rubber-footed cross battens, z=8..24
    for i, x in enumerate((-300, 0, 300)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"cross_batten_{i}", 40, 440, 10), x=x, z=8), *OAK))
        for j, sy in enumerate((-1, 1)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rubber_pad_{i}_{j}", 34, 60, 8), x=x, y=sy * 182, z=0), *RUBBER))
    # eight chamfered longitudinal slats, z=24..40, 12 mm gaps
    for i in range(8):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"long_slat_{i}", 720, 46, 14), y=-207 + i * 59.14, z=18), *OAK))
    return s3d.assembly("bathmat_duckboard_oak", *parts)
