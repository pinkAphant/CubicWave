"""Stainless steel roasting pan with V-rack and glass baster."""
import sand3d as s3d

STEEL = ("brushed_steel", "#c2c8ce")
GLASS = ("glass", "#e6f4f8")
RUBBER = ("rubber", "#dc2626")


def build():
    parts = []
    # Deep rectangular roasting pan (380 x 260 x 72) with open cavity
    pan_outer = s3d.at(s3d.material(s3d.box("roasting_pan_outer", 380, 260, 72), *STEEL), z=0)
    pan_cav = s3d.at(s3d.box("roasting_pan_cavity", 356, 236, 64), z=10)
    pan = s3d.cut(pan_outer, pan_cav)
    parts.append(pan)

    # Riveted side handles
    with s3d.facets(8):
        for side, hx in [("left", -206), ("right", 206)]:
            handle = s3d.at(s3d.material(s3d.cylinder(f"pan_handle_{side}", 24, 48), *STEEL), x=hx, z=48, ry=90)
            parts.append(handle)

    # Wire V-rack inside pan
    for i, rx in enumerate([-110, 0, 110]):
        bar = s3d.at(s3d.material(s3d.box(f"vrack_bar_{i}", 10, 220, 10), *STEEL), x=rx, z=24)
        parts.append(bar)
    cross_bar = s3d.at(s3d.material(s3d.box("vrack_cross_bar", 340, 10, 10), *STEEL), z=24)
    parts.append(cross_bar)

    # Glass turkey baster with red rubber bulb resting on pan rim
    with s3d.facets(8):
        baster_tube = s3d.at(s3d.material(s3d.cylinder("baster_glass_tube", 16, 140), *GLASS), x=-120, y=142, z=82, ry=90)
        baster_bulb = s3d.at(s3d.material(s3d.sphere("baster_rubber_bulb", 36), *RUBBER), x=20, y=142, z=72)
        parts.extend([baster_tube, baster_bulb])

    return s3d.assembly("thx_roasting_pan_rack_baster", *parts)
