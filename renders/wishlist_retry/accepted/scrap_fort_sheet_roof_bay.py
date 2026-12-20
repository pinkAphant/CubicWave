"""Open scrap-fort timber shelter bay with mismatched pitched corrugated roof."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
CONCRETE = ("concrete", "#969288")
GREEN_METAL = ("painted_metal", "#4A6258")
RUST_METAL = ("steel", "#704228")

W, D, H = 2400, 2400, 2450


def build():
    parts = []
    for i, (px, py) in enumerate(((-1080, -1080), (1080, -1080), (-1080, 1080), (1080, 1080))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bucket_footing_{i}", 240, 240, 120), *CONCRETE), x=px, y=py, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_post_{i}", 110, 110, 2120), *PINE), x=px, y=py, z=120))

    for i, py in enumerate((-1080, 0, 1080)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tie_beam_{i}", 2280, 90, 90), *PINE), y=py, z=2140))
    for i, px in enumerate((-1080, 1080)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_beam_{i}", 90, 2280, 90), *PINE), x=px, z=2140))

    # Two pitched mismatched corrugated roof sheets (2400 x 2400 total)
    for i, (rx, mat) in enumerate(((-600, GREEN_METAL), (600, RUST_METAL))):
        parts.append(s3d.at(s3d.material(s3d.box(f"roof_sheet_{i}", 1200, 2400, 30), *mat), x=rx, z=2220, ry=-5 if i == 0 else 5))

    return s3d.assembly("scrap_fort_sheet_roof_bay", *parts)
