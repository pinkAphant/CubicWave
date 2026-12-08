"""part_sway_bar_endlinks — tubular anti-roll sway bar with D-bushings and end-link studs."""
import sand3d as s3d

PAINT = ("painted_metal", "#D84824")
RUBBER = ("rubber", "#222428")
STEEL = ("steel", "#9AA2AA")


def build():
    parts = []
    with s3d.facets(10):
        # U-bent torsion bar: two straight legs + curved bend (bend spans 1200 mm)
        for sx in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"bar_leg_{sx}", 24, 120), x=sx * 588, z=60, ry=90), *PAINT))
        parts.append(s3d.material(
            s3d.wire("bar_bend", [(-588, 0, 60), (-420, 0, 60), (0, 0, 12),
                                   (420, 0, 60), (588, 0, 60)], 24), *PAINT))
        # rubber D-bushings clamping the bar near the ends
        for sx in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"dbushing_{sx}", 44, 60), x=sx * 480, z=60, ry=90), *RUBBER))
        # steel end-link studs rising from the bar ends
        for sx in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"endlink_stud_{sx}", 16, 100), x=sx * 622, z=20), *STEEL))
    return s3d.assembly("part_sway_bar_endlinks", *parts)
