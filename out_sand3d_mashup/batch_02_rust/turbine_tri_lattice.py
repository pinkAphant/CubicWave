"""Classic Rust tri-blade salvage wind turbine on four-leg timber lattice tower 2400x1800x4200 mm."""
import sand3d as s3d

TOWER = ("oak", "#8C643C")
HUB = ("steel", "#454B52")
BLADE = ("painted_metal", "#C6C2B4")
TAIL = ("painted_metal", "#9C3B2B")


def build():
    parts = []
    for lx in (-460, 460):
        for ly in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.box(f"tleg_{lx}_{ly}", 90, 90, 3150), *TOWER), x=lx, y=ly, z=0))
    for bz in range(520, 2950, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x_{bz}", 940, 60, 60), *TOWER), y=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x2_{bz}", 940, 60, 60), *TOWER), y=460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y_{bz}", 60, 940, 60), *TOWER), x=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y2_{bz}", 60, 940, 60), *TOWER), x=460, z=bz))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 960, 960, 80), *TOWER), z=3070))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *HUB), z=3150))
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 54, 620, 54), *HUB), y=620, z=3280))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 30, 420, 480), *TAIL), y=940, z=3190))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *HUB), y=-370, z=3310, rx=90))
    for bi in range(3):
        ang = bi * (360 // 3)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 1080), *BLADE), y=-420, z=3310, ry=ang))
    return s3d.assembly("turbine_tri_lattice", *parts)
