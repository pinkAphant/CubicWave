"""Weighted desk tape dispenser with translucent tape roll and serrated cutter (150x65x80 mm)."""
import sand3d as s3d

BODY = ("plastic", "#23262C")
TAPE = ("glass", "#E8E2B8")
CORE = ("plastic", "#D42626")
CUTTER = ("steel", "#C8D0D8")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("disp_base", 148, 64, 24), *BODY), 4),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("disp_cradle", 72, 58, 52), *BODY), 4), x=24, z=24),
        s3d.at(s3d.material(s3d.box("disp_nose", 36, 48, 22), *BODY), x=-54, z=24),
        s3d.at(s3d.material(s3d.box("serrated_blade", 6, 36, 10), *CUTTER), x=-68, z=44),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_roll", 62, 22), *TAPE), x=24, y=-11, z=48, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_core", 32, 24), *CORE), x=24, y=-12, z=48, rx=90))
    return s3d.assembly("junk_tape_dispenser_weighted", *parts)
