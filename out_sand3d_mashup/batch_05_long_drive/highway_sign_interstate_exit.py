"""Large green desert interstate highway exit sign on twin steel I-beam posts (2150x180x2680 mm)."""
import sand3d as s3d

HWY_GRN = ("painted_metal", "#245C42")
WHT = ("painted_metal", "#D8D4CA")
STEEL = ("steel", "#686D72")


def build():
    parts = []
    for sx in (-640, 640):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_{sx}", 180, 180, 24), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"beam_{sx}", 95, 110, 2540), *STEEL), x=sx, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 2140, 24, 1120), *HWY_GRN), y=-68, z=1520))
    # White border strips + simulated text lines
    parts.append(s3d.at(s3d.material(s3d.box("line_1", 1360, 10, 115), *WHT), y=-82, z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("line_2", 980, 10, 115), *WHT), y=-82, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("arrow", 420, 10, 85), *WHT), x=480, y=-82, z=1710))
    asm = s3d.assembly("highway_sign_interstate_exit", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
