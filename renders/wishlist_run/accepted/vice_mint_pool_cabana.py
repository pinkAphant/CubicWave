"""Vice City C12 miami_mint pool cabana seated at z=0: seafoam mint (#7ed9c4) and coral (#f26d5b) beachfront pool cabana pavilion with louvered sides and striped roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MINT = ("painted_metal", "#7ED9C4")
CORAL = ("painted_metal", "#F26D5B")
CREAM = ("painted_metal", "#F5EFE0")
WATER = ("water", "#38C8E8")
CONCRETE = ("concrete", "#D8D2C4")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pool_deck", 2200, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pool_basin", 1400, 100), *WATER), x=200, z=120))
    for sx in (-760, 760):
        for sy in (-760, 760):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 90, 90, 1900), *MINT), x=sx, y=sy, z=120))
    for sy in (-760, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{sy}", 1520, 40, 120), *CORAL), y=sy, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("roof_coral", 1800, 2200, 120), *CORAL), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("roof_mint", 1800, 1100, 120), *MINT), y=550, z=2130))
    return s3d.assembly("vice_mint_pool_cabana", *parts)
