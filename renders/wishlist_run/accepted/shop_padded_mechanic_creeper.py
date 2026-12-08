"""shop_padded_mechanic_creeper — 440x1020x110 mm padded low-profile mechanic creeper."""
import sand3d as s3d

STEEL = ("steel", "#282C30")
LEATHER = ("leather", "#C82824")
RUBBER = ("rubber", "#1B1D20")


def build():
    parts = []
    # six swivel casters (d=60, z=0..60)
    with s3d.facets(10):
        for i, (cx, cy) in enumerate(((-180, -420), (180, -420), (-180, 0), (180, 0), (-180, 420), (180, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("caster_%d" % i, 60, 40), *RUBBER), x=cx, y=cy, z=0))
    # perimeter frame rails z=40..60
    for i, cx in enumerate((-200, 200)):
        parts.append(s3d.at(s3d.material(s3d.box("frame_rail_%d" % i, 40, 1020, 20), *STEEL), x=cx, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("frame_cross_f", 440, 40, 20), *STEEL), y=-490, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("frame_cross_b", 440, 40, 20), *STEEL), y=490, z=40))
    # vinyl cushion z=60..110
    parts.append(s3d.at(s3d.material(s3d.box("vinyl_cushion", 400, 940, 50), *LEATHER), z=60))
    # raised headrest at rear
    parts.append(s3d.at(s3d.material(s3d.box("headrest", 360, 120, 50), *LEATHER), y=400, z=60))
    # side tool trays
    for i, cx in enumerate((-190, 190)):
        parts.append(s3d.at(s3d.material(s3d.box("tool_tray_%d" % i, 60, 300, 30), *STEEL), x=cx, y=-100, z=60))
    return s3d.assembly("shop_padded_mechanic_creeper", *parts)
