"""Rust C12 neon skin garage door seated at z=0: matte black (#1a1c22) with glowing cyan (#00f0ff) and magenta (#ff2a85) trim sectional roll-up garage door with horizontal ribs and side tracks. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
STEEL = ("brushed_steel", "#7E848A")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"track_{sx}", 180, 180, 2400), x=sx * 1010, z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("header", 2200, 180, 180), z=2220), *BLACK))
    parts.append(s3d.material(s3d.at(s3d.box("door_panel", 1840, 60, 2220), z=0), *BLACK))
    for i in range(6):
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{i}", 1840, 20, 40), y=-40, z=120 + i * 340), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("cyan_strip", 1840, 20, 60), y=-40, z=2100), *CYAN))
    parts.append(s3d.material(s3d.at(s3d.box("magenta_strip", 1840, 20, 60), y=-40, z=0), *MAGENTA))
    return s3d.assembly("c12_neon_garage_door", *parts)
