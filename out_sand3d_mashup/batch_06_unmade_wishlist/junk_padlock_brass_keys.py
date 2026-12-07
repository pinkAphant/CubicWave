"""Solid brass body padlock with steel U-shackle and inserted key (60x30x85 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
STEEL = ("chrome", "#D4DAE0")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("lock_body", 52, 24, 46), *BRASS), 3),
        s3d.at(s3d.material(s3d.box("key_blade", 14, 4, 24), *STEEL), y=-14, z=10, rx=90),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.torus("shackle_arch", 36, 8), *STEEL), z=62, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shackle_l", 8, 22), *STEEL), x=-14, z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shackle_r", 8, 22), *STEEL), x=14, z=44))
    return s3d.assembly("junk_padlock_brass_keys", *parts)
