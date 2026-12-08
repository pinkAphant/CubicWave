"""Wasteland scrap-metal crucible and ingot casting bench seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
DARK_STEEL = ("steel", "#2E3034")
FURNACE = ("painted_metal", "#6E4028")
EMBER = ("light", "#FF5A24")


def build():
    parts = []
    # Welded steel table (1100 x 720 x 860)
    for sx in (-510, 510):
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 56, 56, 820), *DARK_STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1020, 640, 36), *DARK_STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1100, 720, 44), *STEEL), z=820))

    # Propane tilt-furnace drum on trunnions
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_drum", 340, 420), *FURNACE), x=-280, y=0, z=864))
        parts.append(s3d.at(s3d.material(s3d.cylinder("furnace_ember", 240, 40), *EMBER), x=-280, y=0, z=1284))
    parts.append(s3d.at(s3d.material(s3d.box("trunnion_l", 40, 80, 220), *DARK_STEEL), x=-480, y=0, z=864))
    parts.append(s3d.at(s3d.material(s3d.box("trunnion_r", 40, 80, 220), *DARK_STEEL), x=-80, y=0, z=864))

    # Three stepped ingot molds
    for i, mx in enumerate((60, 220, 380)):
        parts.append(s3d.at(s3d.material(s3d.box(f"ingot_mold_{i}", 120, 220, 120), *DARK_STEEL), x=mx, y=0, z=864))

    return s3d.assembly("recycler_crucible_ingot_caster", *parts)
