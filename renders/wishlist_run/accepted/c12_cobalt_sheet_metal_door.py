"""Rust C12 cobalt skin sheet metal door seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) corrugated sheet metal door with welded cross-brace and lever handle. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
DARK = ("steel", "#2A2E33")

W, T, H = 900, 100, 2000


def build():
    parts = []
    # sheet-metal door leaf with a real cut opening
    leaf = s3d.box("door_leaf", W, T, H)
    leaf = s3d.cut(leaf, s3d.at(s3d.box("leaf_opening", 620, T + 40, 1560), z=220))
    parts.append(s3d.material(leaf, *COBALT))
    # corrugated vertical ribs across the leaf face
    for i in range(6):
        parts.append(s3d.material(s3d.at(s3d.box(f"corrugation_{i}", 60, 16, 1900),
                                           x=-375 + i * 150, y=-58, z=50), *STEEL))
    # welded cross-brace bars
    parts.append(s3d.material(s3d.at(s3d.box("brace_h", 860, 20, 60), y=-60, z=950), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("brace_v", 60, 20, 1900), x=300, y=-60, z=50), *STEEL))
    # lever handle on a rose
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("handle_rose", 90, 24), x=-330, y=-50, z=1000, rx=90), *DARK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("lever_handle", 30, 150), x=-330, y=-74, z=1000, ry=90), *STEEL))
    return s3d.assembly("c12_cobalt_sheet_metal_door", *parts)
