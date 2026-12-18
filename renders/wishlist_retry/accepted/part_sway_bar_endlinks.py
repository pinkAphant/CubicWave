"""part_sway_bar_endlinks — 1260x380x120 tubular anti-roll sway bar."""
import sand3d as s3d

PAINT = ("painted_metal", "#d84824")
RUBBER = ("rubber", "#222428")
STEEL = ("steel", "#9aa2aa")


def build():
    parts = []
    with s3d.facets(10):
        # U-bent torsion bar: two arms + front cross tube
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"sway_arm_{sx}", 24, 340), x=sx * 618, y=-170, z=60, rx=-90), *PAINT))
        parts.append(s3d.material(s3d.at(s3d.cylinder("sway_cross_tube", 24, 1236), x=-618, y=170, z=60, ry=90), *PAINT))
        # Rubber D-bushings at the arm roots
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"dbushing_{sx}", 60, 40), x=sx * 560, y=170, z=60, ry=90), *RUBBER))
        # End-link studs rising from the arm tips
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"endlink_stud_{sx}", 16, 60), x=sx * 618, y=-170, z=60), *STEEL))
    return s3d.assembly("part_sway_bar_endlinks", *parts)
