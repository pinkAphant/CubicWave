"""Rack-and-pinion steering assembly seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#222428")
STEEL = ("steel", "#383C42")


def build():
    parts = []
    with s3d.facets(10):
        rack = s3d.at(s3d.material(s3d.cylinder("steering_rack_tube", 48, 1180), *ALU), x=-590, z=90, ry=90)
        parts.append(rack)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bellows_boot_{sx}", 110, 180), *RUBBER), x=sx * 410, z=90, ry=sx * 90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tie_rod_end_{sx}", 36, 120), *STEEL), x=sx * 590, z=90, ry=sx * 90))
        pinion = s3d.at(s3d.material(s3d.cylinder("pinion_stub", 72, 120), *STEEL), x=0, y=-60, z=90, rx=90)
        parts.append(pinion)
    return s3d.assembly("part_rack_pinion_steering", *parts)
