"""Adjustable tropical bamboo party limbo game set."""
import sand3d as s3d

BAMBOO = ("oak", "#c8a97e")
PINK = ("painted_metal", "#ec4899")
TEAL = ("painted_metal", "#14b8a6")


def build():
    parts = []
    for side, sx in [("left", -750), ("right", 750)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"weighted_base_{side}", 150, 320, 60), *BAMBOO), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_pole_{side}", 44, 44, 1460), *BAMBOO), x=sx, z=60))
        parts.append(s3d.at(s3d.material(s3d.box(f"notch_peg_{side}", 60, 20, 20), *TEAL), x=sx, y=-32, z=1220))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("limbo_crossbar", 40, 1500), *PINK), x=-750, z=1280, ry=90))
        for i, sx in enumerate((-500, -250, 0, 250, 500)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"crossbar_stripe_{i}", 44, 80), *TEAL), x=sx - 40, z=1280, ry=90))

    return s3d.assembly("party_limbo_pole_tiki_stand", *parts)
