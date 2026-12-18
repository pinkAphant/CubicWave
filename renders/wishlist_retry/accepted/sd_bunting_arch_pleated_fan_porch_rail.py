"""Patriotic porch railing with pleated bunting fans."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
RED = ("fabric", "#D82228")
WHITE = ("fabric", "#F4F0EA")
BLUE = ("fabric", "#2452B8")


def build():
    parts = []
    with s3d.facets(8):
        for x in (-1080, 1080):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rail_post_{x}", 42, 1000), *PINE), x=x, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_rail", 32, 2200), *PINE), x=-1100, z=220, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_rail", 48, 2200), *PINE), x=-1100, z=1000, ry=90))
        for x in range(-900, 901, 300):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"baluster_{x}", 24, 780), *PINE), x=x, z=220))
    for i, (x, mat) in enumerate(((-700, RED), (0, WHITE), (700, BLUE))):
        parts.append(s3d.at(s3d.material(s3d.box(f"fan_stem_{i}", 18, 18, 120), *mat), x=x, y=-24, z=910))
        parts.append(s3d.at(s3d.material(s3d.wedge(f"fan_pleat_{i}", 420, 18, 240, top=20), *mat), x=x, y=-24, z=670))
    return s3d.assembly("sd_bunting_arch_pleated_fan_porch_rail", *parts)
