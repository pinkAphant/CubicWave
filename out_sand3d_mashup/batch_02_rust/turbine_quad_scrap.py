"""Four-blade scrap-sheet wind turbine with corrugated tail fin 2300x1600x3900 mm."""
import sand3d as s3d

TOWER = ("steel", "#44494F")
HUB = ("painted_metal", "#7C442B")
BLADE = ("painted_metal", "#68747C")
TAIL = ("painted_metal", "#B8842E")


def build():
    parts = []
    for lx in (-460, 460):
        for ly in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.box(f"tleg_{lx}_{ly}", 90, 90, 2850), *TOWER), x=lx, y=ly, z=0))
    for bz in range(520, 2650, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x_{bz}", 940, 60, 60), *TOWER), y=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x2_{bz}", 940, 60, 60), *TOWER), y=460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y_{bz}", 60, 940, 60), *TOWER), x=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y2_{bz}", 60, 940, 60), *TOWER), x=460, z=bz))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 960, 960, 80), *TOWER), z=2770))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *HUB), z=2850))
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 54, 620, 54), *HUB), y=620, z=2980))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 30, 420, 480), *TAIL), y=940, z=2890))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *HUB), y=-370, z=3010, rx=90))
    for bi in range(4):
        ang = bi * (360 // 4)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 1080), *BLADE), y=-420, z=3010, ry=ang))
    return s3d.assembly("turbine_quad_scrap", *parts)
