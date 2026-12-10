"""Vice City C12 beach_pastel Art Deco circular porthole window with sill."""
import sand3d as s3d

BEIGE = ("concrete", "#E0CBB0")
BLUE = ("painted_metal", "#8ECAE6")
GLASS = ("glass", "#D8EFF6")


def build():
    parts = []
    # Lower sill seated at z=0
    sill = s3d.at(s3d.material(s3d.box("porthole_sill", 300, 1100, 120), *BEIGE), z=0)
    parts.append(sill)

    with s3d.facets(8):
        # Circular porthole outer ring (axis along X, diameter 980 mm -> total Y/Z = 980 mm)
        outer_ring = s3d.at(
            s3d.material(s3d.tube("porthole_outer_ring", 980, 820, 120), *BLUE),
            x=-60, y=0, z=590, ry=90,
        )
        # Glass pane
        pane = s3d.at(
            s3d.material(s3d.cylinder("porthole_glass_pane", 820, 24), *GLASS),
            x=-12, y=0, z=590, ry=90,
        )
        parts.extend([outer_ring, pane])

    # Radiating mullions across the porthole
    for i, (my, mz) in enumerate([(0, 590), (0, 180), (0, 1000), (-205, 590), (205, 590)]):
        if i == 0:
            mull_v = s3d.at(s3d.material(s3d.box(f"mull_v_{i}", 36, 36, 820), *BLUE), x=-24, y=0, z=180)
            mull_h = s3d.at(s3d.material(s3d.box(f"mull_h_{i}", 36, 820, 36), *BLUE), x=-24, y=0, z=572)
            parts.extend([mull_v, mull_h])
        else:
            parts.append(s3d.at(s3d.material(s3d.box(f"mull_{i}", 36, 36, 36), *BLUE), x=-24, y=my, z=mz))

    return s3d.assembly("vice_beach_porthole_window", *parts)
