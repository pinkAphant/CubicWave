"""Improvised wasteland bed built from 2 wooden pallets, salvaged mattress, and rolled blanket (1220x1920x465 mm)."""
import sand3d as s3d

PINE = ("pine", "#8E6E4A")
MAT = ("fabric", "#B6A88E")
BLANKET = ("fabric", "#5C6848")


def build():
    parts = []
    # Two wooden pallets laid end-to-end as bed platform
    for py in (-480, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"pal_base_{py}", 1200, 920, 135), *PINE), y=py, z=0))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("salvage_mat", 1040, 1840, 185), *MAT), 26), z=135))
    # Rolled olive sleeping bag / blanket across foot of bed
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rolled_blanket", 185, 860), *BLANKET), x=-430, y=-620, z=410, ry=90))
    asm = s3d.assembly("motel_bed_pallet_improvised", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
