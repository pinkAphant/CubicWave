"""Six-blade homestead farm windmill on tapered steel tower 2100x1600x4100 mm."""
import sand3d as s3d

TOWER = ("steel", "#4C5258")
BLADE = ("brushed_steel", "#8C949C")
TAIL = ("painted_metal", "#A83A2C")


def build():
    parts = []
    for lx in (-460, 460):
        for ly in (-460, 460):
            parts.append(s3d.at(s3d.material(s3d.box(f"tleg_{lx}_{ly}", 90, 90, 3050), *TOWER), x=lx, y=ly, z=0))
    for bz in range(520, 2850, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x_{bz}", 940, 60, 60), *TOWER), y=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_x2_{bz}", 940, 60, 60), *TOWER), y=460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y_{bz}", 60, 940, 60), *TOWER), x=-460, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_y2_{bz}", 60, 940, 60), *TOWER), x=460, z=bz))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 960, 960, 80), *TOWER), z=2970))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *TOWER), z=3050))
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 54, 620, 54), *TOWER), y=620, z=3180))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 30, 420, 480), *TAIL), y=940, z=3090))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *TOWER), y=-370, z=3210, rx=90))
    for bi in range(6):
        ang = bi * (360 // 6)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 1080), *BLADE), y=-420, z=3210, ry=ang))
    return s3d.assembly("turbine_farm_windmill", *parts)
