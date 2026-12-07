"""Three-panel folding camp solar kit with kickstand struts 1860x860x820 mm."""
import sand3d as s3d

FRAME = ("plastic", "#282C30")
CELL = ("glass", "#1A2E4E")
STEEL = ("brushed_steel", "#687078")
TRIM = ("painted_metal", "#C67C28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 110, 780, 70), *STEEL), x=-750, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 110, 780, 70), *STEEL), x=750, z=0))
    for sx in (-750, 750):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 64, 64, 420), *STEEL), x=sx, y=-290, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 64, 64, 880), *STEEL), x=sx, y=290, z=70))
    for sx in (-610, 0, 610):
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_f_{sx}", 580, 800, 44), *FRAME), x=sx, z=710, rx=-26))
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_c_{sx}", 520, 740, 18), *CELL), x=sx, z=748, rx=-26))
    return s3d.assembly("solar_foldable_camp", *parts)
