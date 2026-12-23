"""Pine workbench with four legs, lower shelf, and front steel vise."""
import sand3d as s3d

PINE = ("pine", "#C89B6A")
STEEL = ("steel", "#8A8F98")

WIDTH = 900
DEPTH = 400
HEIGHT = 750
TOP_T = 60


def build():
    parts = []
    # Four square legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-380, -140), (380, -140), (-380, 140), (380, 140))):
            leg = s3d.at(s3d.material(s3d.box(f"leg_{i}", 60, 60, HEIGHT - TOP_T), *PINE), x=lx, y=ly, z=0)
            parts.append(leg)

    # Lower shelf at z=180
    shelf = s3d.at(s3d.material(s3d.box("lower_shelf", WIDTH - 120, DEPTH - 80, 24), *PINE), z=180)
    parts.append(shelf)

    # Top slab 60 mm thick (z=690..750)
    top = s3d.at(s3d.material(s3d.box("workbench_top", WIDTH, DEPTH, TOP_T), *PINE), z=HEIGHT - TOP_T)
    parts.append(top)

    # Steel vise on front edge (-Y)
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 140, 120, 40), *STEEL), x=-260, y=-140, z=HEIGHT)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_jaw", 140, 40, 110), *STEEL), x=-260, y=-180, z=HEIGHT + 40)
    parts.extend([vise_base, vise_jaw])

    return s3d.assembly("app_880d567b", *parts)
