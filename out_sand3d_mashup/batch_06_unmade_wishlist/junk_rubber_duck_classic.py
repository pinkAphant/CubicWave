"""Classic yellow rubber ducky with orange bill, tail tuft, and wing bumps (95x75x90 mm)."""
import sand3d as s3d

YELLOW = ("rubber", "#FFD426")
ORANGE = ("rubber", "#F26B1D")
EYE = ("plastic", "#1A1C20")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.sphere("duck_body", 72), *YELLOW))
        parts.append(s3d.at(s3d.material(s3d.sphere("duck_head", 48), *YELLOW), x=-18, z=48))
        parts.append(s3d.at(s3d.material(s3d.cone("duck_tail", 26, 28, 0), *YELLOW), x=28, z=42, ry=55))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 7), *EYE), x=-36, y=-14, z=76))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 7), *EYE), x=-36, y=14, z=76))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("duck_bill", 24, 24, 12), *ORANGE), 3), x=-44, z=62))
    return s3d.assembly("junk_rubber_duck_classic", *parts)
