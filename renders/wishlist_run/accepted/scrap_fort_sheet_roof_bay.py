"""scrap_fort_sheet_roof_bay — 2400x2400x2450 mm open shelter bay.

Four pine corner posts in concrete bucket footings, timber purlins, and a
pitched mismatched painted_metal / steel corrugated roof.
"""
import sand3d as s3d

PINE = ("pine", "#8a6d4a")
CONCRETE = ("concrete", "#969288")
METAL_A = ("painted_metal", "#4a6258")
METAL_B = ("steel", "#704228")

POST = 120
HALF = 1080


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        x, y = sx * HALF, sy * HALF
        parts.append(s3d.material(
            s3d.at(s3d.box(f"bucket_footing_{i}", 240, 240, 160), x=x, y=y, z=0),
            *CONCRETE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"corner_post_{i}", POST, POST, 2090), x=x, y=y, z=160),
            *PINE))

    # roof purlins spanning between the post tops
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"purlin_{i}", 2280, 100, 90), y=sy * HALF, z=2250),
            *PINE))

    # pitched roof: two mismatched corrugated sheets meeting at the ridge
    ridge = 2450
    eave = 2280
    for i, sy in enumerate((-1, 1)):
        mat = METAL_A if sy < 0 else METAL_B
        sheet = s3d.material(
            s3d.at(s3d.box(f"roof_sheet_{i}", 2400, 1240, 30), y=sy * 600,
                   z=(eave + ridge) // 2 - 15, rx=-sy * 8),
            *mat)
        parts.append(sheet)

    return s3d.assembly("scrap_fort_sheet_roof_bay", *parts)
