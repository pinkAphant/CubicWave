"""Mesh carry bag of soccer training cones beside a classic pentagon soccer ball."""
import sand3d as s3d

BAG = ("fabric", "#2A3240")
ORANGE = ("plastic", "#FF7B24")
WHITE = ("plastic", "#F6F6F2")
BLACK = ("leather", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        # Mesh carry bag of 6 bright orange agility cones
        parts.append(s3d.at(s3d.material(s3d.cylinder("mesh_carry_bag", 160, 180), *BAG), x=-140, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("cone_stack_1", 120, 110, d2=24), *ORANGE), x=-140, z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("cone_stack_2", 120, 110, d2=24), *ORANGE), x=-140, z=290))
        # Classic pentagon soccer ball
        parts.append(s3d.at(s3d.material(s3d.sphere("soccer_ball", 220), *WHITE), x=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ball_pentagon_patch", 90, 12), *BLACK), x=120, z=214))
    asm = s3d.assembly("hobby_soccer_ball_cone_drill_set", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
