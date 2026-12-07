"""Tortoise-shell reading glasses resting with folded temple arms (142x52x32 mm)."""
import sand3d as s3d

FRAME = ("plastic", "#6E3B1E")
LENS = ("glass", "#DCEEF4")


def build():
    parts = [
        s3d.at(s3d.material(s3d.box("bridge", 22, 8, 8), *FRAME), y=-18, z=26),
        s3d.at(s3d.material(s3d.box("temple_l", 125, 6, 8), *FRAME), x=-6, y=4, z=24, rz=8),
        s3d.at(s3d.material(s3d.box("temple_r", 125, 6, 8), *FRAME), x=6, y=14, z=24, rz=-8),
    ]
    with s3d.facets(10):
        for sgn, nm in ((-1, "l"), (1, "r")):
            parts.append(s3d.at(s3d.material(s3d.torus(f"rim_{nm}", 46, 6), *FRAME), x=sgn * 34, y=-18, z=26, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_{nm}", 38, 4), *LENS), x=sgn * 34, y=-20, z=26, rx=90))
    return s3d.assembly("nightstand_reading_glasses_folded", *parts)
