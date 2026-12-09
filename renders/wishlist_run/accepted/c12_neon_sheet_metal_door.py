"""Rust C12 neon skin sheet metal door seated at z=0: matte black (#1a1c22) with glowing cyan (#00f0ff) and magenta (#ff2a85) trim corrugated sheet metal door with welded cross-brace and lever handle. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 100, 900, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 100, 60, 2000), *BLACK), y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 100, 60, 2000), *BLACK), y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 100, 900, 60), *BLACK), z=1940))
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 40, 780, 1900), *BLACK), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("neon_cyan", 12, 700, 30), *CYAN), x=26, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("neon_magenta", 12, 30, 1800), *MAGENTA), x=26, y=-350, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("neon_magenta", 12, 30, 1800), *MAGENTA), x=26, y=350, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 30, 120, 30), *STEEL), x=35, y=-280, z=1000))
    return s3d.assembly("c12_neon_sheet_metal_door", *parts)
