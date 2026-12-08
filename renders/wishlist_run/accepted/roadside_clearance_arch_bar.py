"""Drive-thru height-clearance gantry arch with hanging warning bar."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4B424")
RED = ("plastic", "#C82824")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Goal-post frame (3200 x 320 x 2860)
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"base_plate_{side}", 320, 320, 40), *YELLOW), x=sx * 1440, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{side}", 140, 140, 2720), *YELLOW), x=sx * 1440, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 3200, 160, 140), *YELLOW), z=2720))

    # Hanging red clearance bar on chains
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chain_{side}", 24, 260), *STEEL), x=sx * 600, z=2460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("clearance_bar", 120, 2400), *RED), x=-1200, z=2400, ry=90))

    return s3d.assembly("roadside_clearance_arch_bar", *parts)
