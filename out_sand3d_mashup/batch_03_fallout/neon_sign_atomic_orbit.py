"""Circular atomic-orbit retro cafe roadside neon totem (1900x640x3500mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#288488")
NEON1 = ("light", "#58F2FF")
NEON2 = ("light", "#FF8A38")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing", 760, 640, 240), *CONCRETE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 200, 2400), *STEEL), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sign_disc", 1420, 240), *BODY), y=120, z=2640, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("orbit_ring_1", 1740, 68), *NEON1), z=2640, rx=68, ry=24))
        parts.append(s3d.at(s3d.material(s3d.torus("orbit_ring_2", 1740, 68), *NEON2), z=2640, rx=68, ry=-24))
    return s3d.assembly("neon_sign_atomic_orbit", *parts)
