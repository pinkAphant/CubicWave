"""Six-slot walnut watch valet box with hinged glass lid and velvet pillows."""
import sand3d as s3d

WIDTH = 310
DEPTH = 118
HEIGHT = 84
WALNUT = ("walnut", "#5C3B24")
GLASS = ("glass", "#DCEEF5")
VELVET = ("velvet", "#C8BFA8")


def build():
    parts = []
    # Hollowed walnut base box (310 x 118 x 56)
    outer_box = s3d.at(s3d.box("watch_box_base", WIDTH, DEPTH, 56), z=0)
    inner_cut = s3d.at(s3d.box("watch_box_cavity", WIDTH - 20, DEPTH - 20, 44), z=12)
    base = s3d.material(s3d.cut(outer_box, inner_cut), *WALNUT)
    parts.append(base)

    # Six velvet watch pillows seated inside the cavity
    with s3d.facets(6):
        for i in range(6):
            px = -115 + i * 46
            pillow = s3d.at(s3d.cylinder(f"watch_pillow_{i}", 34, 28), x=px, y=0, z=12)
            parts.append(s3d.material(pillow, *VELVET))

    # Hinged glass display lid (z=56..84)
    lid_frame = s3d.at(s3d.box("watch_box_lid_frame", WIDTH, DEPTH, 12), z=56)
    lid_glass = s3d.at(s3d.box("watch_box_lid_glass", WIDTH - 24, DEPTH - 24, 16), z=68)
    lid_group = s3d.group(
        "watch_box_lid",
        s3d.material(lid_frame, *WALNUT),
        s3d.material(lid_glass, *GLASS),
    )
    parts.append(s3d.joint("watch_box_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("watch_box_velvet_6slot", *parts)
