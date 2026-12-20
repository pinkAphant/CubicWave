"""Wire-prong scalp massager with twelve spring fingers and a brushed cap."""
import math
import sand3d as s3d

STEEL = ("steel", "#B6BEC6")
BRUSHED = ("brushed_steel", "#C8CFD6")
BEAD = ("plastic", "#3888D4")


def build():
    parts = []
    with s3d.facets(4):
        for i in range(12):
            angle = math.radians(i * 30)
            x = round(32 * math.cos(angle))
            y = round(32 * math.sin(angle))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"spring_finger_{i}", 10, 170), *STEEL), x=x, y=y, z=10))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bead_tip_{i}", 18), *BEAD), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_cap", 105, 45), *BRUSHED), z=180))
    return s3d.assembly("massager_scalp_spider", *parts)
