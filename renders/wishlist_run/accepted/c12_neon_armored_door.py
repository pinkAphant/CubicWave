"""Rust C12 neon skin armored door seated at z=0: matte black (#1a1c22) with glowing cyan (#00f0ff) and magenta (#ff2a85) trim heavy armored door with riveted frame, viewing slit, and locking wheel. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
STEEL = ("steel", "#343A42")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")


def build():
    parts = []
    for side, x in (("left", -455), ("right", 455)):
        parts.append(s3d.material(s3d.at(s3d.box(f"jamb_{side}", 90, 120, 2050), x=x, z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("lintel", 990, 120, 100), z=1950), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("threshold", 820, 120, 30), z=0), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("door_leaf", 820, 60, 1920), z=30), *BLACK))
    parts.append(s3d.material(s3d.at(s3d.box("cyan_edge", 24, 76, 1880), x=-390, z=50), *CYAN))
    parts.append(s3d.material(s3d.at(s3d.box("magenta_edge", 24, 76, 1880), x=390, z=50), *MAGENTA))
    parts.append(s3d.material(s3d.at(s3d.box("viewing_slit", 300, 76, 40), z=1450), *CYAN))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.torus("locking_wheel", 260, 30), x=220, y=-55, z=1000, rx=90), *MAGENTA))
    return s3d.assembly("c12_neon_armored_door", *parts)
