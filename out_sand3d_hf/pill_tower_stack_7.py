"""Seven alternating screw-pod tiers, 54 x 54 x 148 mm."""
import sand3d as s3d

BLUE = ("plastic", "#42A5F5")
PEARL = ("plastic", "#E8ECEF")
DIAMETER = 54
HEIGHT = 148


def build():
    parts = []
    z = 0
    with s3d.facets(20):
        for tier in range(7):
            height = 22 if tier == 6 else 21
            profile = s3d.polygon(10, DIAMETER)
            puck = s3d.extrude(f"threaded_puck_{tier + 1}", profile, height, taper=2)
            parts.append(s3d.at(s3d.material(puck, *(BLUE if tier % 2 == 0 else PEARL)), z=z))
            z += height
    return s3d.assembly("pill_tower_stack_7", *parts)
