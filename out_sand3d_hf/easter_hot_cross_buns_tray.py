import sand3d as s3d

STEEL = ("brushed_steel", "#c2c8ce")
BUN = ("oak", "#c88a4b")
ICING = ("snow", "#faf7f2")


def build():
    parts = [s3d.at(s3d.material(s3d.box("baking_sheet_base", 290, 220, 10), *STEEL), z=0)]
    for side in [-1, 1]:
        parts.append(s3d.at(s3d.material(s3d.box(f"raised_long_pan_rim_{side}", 290, 10, 24), *STEEL), y=side * 105, z=10))
        parts.append(s3d.at(s3d.material(s3d.box(f"raised_short_pan_rim_{side}", 10, 200, 24), *STEEL), x=side * 140, z=10))
    with s3d.facets(8):
        for i in range(6):
            x = -88 + (i % 3) * 88
            y = -48 + (i // 3) * 96
            parts.append(s3d.at(s3d.material(s3d.cone(f"glazed_golden_bun_{i}", 76, 45, d2=48), *BUN), x=x, y=y, z=10))
            parts.append(s3d.at(s3d.material(s3d.box(f"icing_cross_long_{i}", 12, 56, 10), *ICING), x=x, y=y, z=55))
            parts.append(s3d.at(s3d.material(s3d.box(f"icing_cross_short_{i}", 56, 12, 10), *ICING), x=x, y=y, z=55))
    return s3d.assembly("easter_hot_cross_buns_tray", *parts)
