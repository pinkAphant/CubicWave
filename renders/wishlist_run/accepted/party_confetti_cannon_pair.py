"""Pair of spring-loaded gold confetti popper tubes, one mid-burst."""
import sand3d as s3d

FABRIC = ("fabric", "#1e2226")
BRASS = ("brass", "#d4a843")
PINK = ("fabric", "#ec4899")
YELLOW = ("fabric", "#facc15")
BLUE = ("fabric", "#38bdf8")


def build():
    parts = []
    with s3d.facets(8):
        for i, cx in enumerate((-45, 45)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"twist_base_{i}", 56, 24), *FABRIC), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brass_collar_{i}", 48, 16), *BRASS), x=cx, z=24))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"popper_tube_{i}", 40, 120), *FABRIC), x=cx, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brass_rim_{i}", 44, 12), *BRASS), x=cx, z=160))
    # mid-burst confetti cloud above the left popper
    for i, (cx, cy, cz, mat) in enumerate((
            (-45, 0, 210, PINK), (-70, 10, 250, YELLOW), (-20, -10, 260, BLUE),
            (-55, -15, 290, PINK), (-30, 15, 300, YELLOW), (-65, 5, 220, BLUE))):
        parts.append(s3d.at(s3d.material(s3d.box(f"confetti_{i}", 16, 16, 10), *mat), x=cx, y=cy, z=cz))
    return s3d.assembly("party_confetti_cannon_pair", *parts)
