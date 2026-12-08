"""Patriotic porch railing with three pleated bunting fans."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
RED = ("fabric", "#D82228")
WHITE = ("fabric", "#F4F0EA")
BLUE = ("fabric", "#2452B8")


def build():
    parts = []
    for x in (-1060, 1060):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{x}", 80, 80, 1150), *PINE), x=x, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 2200, 80, 70), *PINE), z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_rail", 2040, 60, 60), *PINE), z=120))
    for i, x in enumerate(range(-840, 841, 240)):
        parts.append(s3d.at(s3d.material(s3d.box(f"baluster_{i}", 30, 30, 900), *PINE), x=x, z=180))
    for i, (x, mat) in enumerate(((-650, RED), (0, WHITE), (650, BLUE))):
        parts.append(s3d.at(s3d.material(s3d.box(f"fan_mount_{i}", 120, 20, 120), *mat), x=x, y=-50, z=960))
        parts.append(s3d.at(s3d.material(s3d.wedge(f"pleated_fan_{i}", 520, 20, 260), *mat), x=x, y=-50, z=700))
    return s3d.assembly("sd_bunting_arch_pleated_fan_porch_rail", *parts)
