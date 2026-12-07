"""Dimpled yellow foam stress ball resting in a dark rubber desk ring (76x76x74 mm)."""
import sand3d as s3d

RING = ("rubber", "#242830")
FOAM = ("foam", "#FFD43B")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.torus("desk_ring", 56, 12), *RING))
        parts.append(s3d.at(s3d.material(s3d.sphere("stress_orb", 72), *FOAM), z=4))
    return s3d.assembly("junk_stress_ball_squeeze", *parts)
