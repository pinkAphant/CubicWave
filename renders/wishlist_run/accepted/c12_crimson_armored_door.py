"""Rust C12 crimson skin armored door seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) heavy armored door with riveted frame, viewing slit, and locking wheel. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brass", "#C59B27")
STEEL = ("steel", "#363B40")

W, T, H = 950, 120, 2050


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"jamb_{sx}", 60, T, H), x=sx * (W / 2 - 30)), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("lintel", W - 120, T, 60), z=H - 60), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("threshold", W - 120, T, 40), z=40), *STEEL))
    # armored leaf with viewing slit
    leaf = s3d.at(s3d.box("door_leaf", W - 120, 60, H - 100), z=40)
    slit = s3d.at(s3d.box("viewing_slit", 300, 100, 60), z=1500)
    parts.append(s3d.material(s3d.cut(leaf, slit), *CRIMSON))
    # brass rivet strips
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"rivet_strip_{sx}", 60, 20, H - 200), x=sx * (W / 2 - 120), y=-40, z=100), *BRASS))
    # locking wheel
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.torus("lock_wheel", 260, 30), y=-60, z=1050, rx=90), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("lock_hub", 80, 60), y=-30, z=1050, rx=90), *BRASS))
    return s3d.assembly("c12_crimson_armored_door", *parts)
