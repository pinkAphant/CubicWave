"""Three-slot leatherette eyewear organizer with a hinged glass lid."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 175, 165, 68
LEATHER = ("leather", "#5E3D24")
VELVET = ("velvet", "#D8D4C8")
GLASS = ("glass", "#E4F2F8")


def build():
    outer = s3d.at(s3d.box("walnut_tray_outer", WIDTH, DEPTH, 58), z=0)
    inner = s3d.at(s3d.box("eyewear_cavity_tool", 159, 149, 50), z=8)
    tray = s3d.material(s3d.cut(outer, inner), *LEATHER)
    parts = [tray]
    for i, x in enumerate((-53, 0, 53)):
        parts.append(s3d.material(s3d.at(s3d.box(f"velvet_divider_{i}", 8, 149, 42), x=x, z=8), *VELVET))
    lid = s3d.at(s3d.material(s3d.box("glass_lid_pane", 163, 153, 10), *GLASS), z=58)
    lid = s3d.group("eyewear_box_lid", lid)
    s3d.joint("eyewear_box_hinge", lid, on=s3d.bbox(tray, "+Y+Z"), axis="X", range=(0, 100))
    return s3d.assembly("eyewear_display_3slot", *parts, lid)
