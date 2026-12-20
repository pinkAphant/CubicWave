"""Twin studio 2-way DJ monitors on weighted steel stands."""
import sand3d as s3d

METAL = ("painted_metal", "#1d2024")
STEEL = ("steel", "#23262a")
YELLOW = ("painted_metal", "#e8c020")
FOAM = ("foam", "#141619")


def build():
    parts = []
    for side in [-1, 1]:
        sx = side * 260
        parts.append(s3d.material(s3d.at(s3d.box(f"stand_foot_{side}", 220, 420, 24), x=sx, z=0), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"stand_post_{side}", 48, 48, 620), x=sx, z=24), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"stand_top_{side}", 280, 280, 24), x=sx, z=644), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"cabinet_{side}", 280, 260, 682), x=sx, z=668), *METAL))
        parts.append(s3d.material(s3d.at(s3d.box(f"baffle_{side}", 256, 16, 654), x=sx, y=-132, z=682), *FOAM))
        with s3d.facets(12):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"woofer_{side}", 190, 22), x=sx, y=-132, z=820, rx=90), *YELLOW))
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"tweeter_{side}", 90, 22), x=sx, y=-132, z=1160, rx=90), *YELLOW))
    return s3d.assembly("ev_line_array_dj_monitor_pair", *parts)
