"""Rust C12 toxic skin armored door seated at z=0: acid green (#65c728) and corroded iron (#4a4e52) heavy armored door with riveted frame, viewing slit, and locking wheel. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 950, 120, 2050
IRON = ("steel", "#4a4e52")
GREEN = ("painted_metal", "#65c728")
DARK = ("steel", "#23262a")
GLASS = ("glass", "#9be870")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"jamb_{sx}", 60, D, H), x=sx * (W / 2 - 30), z=0), *IRON))
    parts.append(s3d.material(s3d.at(s3d.box("lintel", W - 120, D, 60), z=H - 60), *IRON))
    parts.append(s3d.material(s3d.at(s3d.box("threshold", W - 120, D, 40), z=0), *IRON))
    parts.append(s3d.material(s3d.at(s3d.box("door_leaf", 830, 60, 1950), z=40), *GREEN))
    parts.append(s3d.material(s3d.at(s3d.box("slit_frame", 300, 76, 120), z=1400), *DARK))
    parts.append(s3d.material(s3d.at(s3d.box("slit_glass", 260, 84, 80), z=1420), *GLASS))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("lock_wheel", 220, 40), x=250, y=-50, z=1050, rx=90), *IRON))
    for i, z in enumerate((300, 975, 1650)):
        parts.append(s3d.material(s3d.at(s3d.box(f"brace_{i}", 830, 20, 60), y=-40, z=z), *IRON))
    return s3d.assembly("c12_toxic_armored_door", *parts)
