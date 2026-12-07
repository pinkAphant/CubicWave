"""Glazed ceramic catch-all key bowl holding brass and steel keys on a ring (160x160x56 mm)."""
import sand3d as s3d

BOWL = ("ceramic", "#3B6E78")
BRASS = ("brass", "#DFB13B")
STEEL = ("steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        prof = s3d.poly([(36, 0), (68, 18), (80, 52), (72, 52), (60, 20), (0, 12), (0, 0)])
        parts.append(s3d.material(s3d.revolve("ceramic_bowl", prof), *BOWL))
        parts.append(s3d.at(s3d.material(s3d.torus("key_ring", 28, 3), *STEEL), x=-8, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("key_1", 46, 14, 3), *BRASS), x=18, y=-10, z=14, rz=-22))
    parts.append(s3d.at(s3d.material(s3d.box("key_2", 44, 14, 3), *STEEL), x=14, y=14, z=16, rz=28))
    return s3d.assembly("nightstand_key_bowl_ceramic", *parts)
