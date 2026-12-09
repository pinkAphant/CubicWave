"""Rust C12 forest skin sheet metal door seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) corrugated sheet metal door with welded cross-brace and lever handle. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, T, H = 900, 100, 2000
OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#9AA0A6")


def build():
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(s3d.at(s3d.box(f"jamb_{tag}", 60, T, H), x=sx * (W / 2 - 30)), *OLIVE))
    parts.append(s3d.material(s3d.at(s3d.box("lintel", W - 120, T, 60), z=H - 60), *OLIVE))
    parts.append(s3d.material(s3d.at(s3d.box("threshold", W - 120, T, 40), z=40), *STEEL))
    # corrugated sheet: 9 vertical ribs across the leaf
    for i in range(9):
        x = -340 + i * 85
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{i}", 70, 24, 1860), x=x, y=-38, z=80), *OLIVE))
    # welded cross-brace
    parts.append(s3d.material(s3d.at(s3d.box("brace_a", 900, 20, 60), y=30, z=970, ry=45), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("brace_b", 900, 20, 60), y=30, z=970, ry=-45), *OAK))
    # lever handle on a stand-off plate
    parts.append(s3d.material(s3d.at(s3d.box("handle_plate", 120, 20, 160), x=320, y=-56, z=980), *STEEL))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("lever", 30, 140), x=320, y=-66, z=1060, ry=90), *STEEL))
    return s3d.assembly("c12_forest_sheet_metal_door", *parts)
