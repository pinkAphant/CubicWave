"""Three-slot walnut leatherette eyewear organizer with hinged glass lid."""
import sand3d as s3d

WALNUT = ("walnut", "#5E3D24")
VELVET = ("velvet", "#D8D4C8")
GLASS = ("glass", "#E4F2F8")

WIDTH = 175
DEPTH = 165
HEIGHT = 68


def build():
    parts = []
    # Walnut base tray (175 x 165 x 44)
    base = s3d.at(s3d.material(s3d.box("walnut_base", WIDTH, DEPTH, 44), *WALNUT), z=0)
    parts.append(base)

    # Velvet interior liner (155 x 145 x 10)
    liner = s3d.at(s3d.material(s3d.box("velvet_liner", 155, 145, 10), *VELVET), z=44)
    parts.append(liner)

    # Two velvet dividers (10 x 145 x 14)
    for idx, dx in enumerate((-28, 28)):
        div = s3d.at(s3d.material(s3d.box(f"velvet_divider_{idx}", 10, 145, 14), *VELVET), x=dx, z=54)
        parts.append(div)

    # Hinged glass top lid (175 x 165 x 10)
    lid = s3d.at(s3d.material(s3d.box("glass_top_lid", WIDTH, DEPTH, 10), *GLASS), z=58)
    lid_grp = s3d.group("eyewear_lid_group", lid)
    s3d.joint(
        "eyewear_box_hinge",
        lid_grp,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(lid_grp)

    return s3d.assembly("eyewear_display_3slot", *parts)
