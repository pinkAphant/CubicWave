"""Rust C12 bone skin armored door seated at z=0: bleached bone (#d9d2c5) and driedleather (#5a3825) heavy armored door with riveted frame, viewing slit, and locking wheel. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BONE = ("concrete", "#d9d2c5")
LEATHER = ("leather", "#5a3825")
STEEL = ("steel", "#3b3f45")
DARK = ("painted_metal", "#222528")

W, D, H = 950, 120, 2050


def build():
    s3d.facets(8)
    parts = []
    # heavy riveted frame
    parts.append(s3d.at(s3d.material(s3d.box("frame_jamb_l", 90, D, H), *BONE), x=-(W / 2 - 45), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_jamb_r", 90, D, H), *BONE), x=(W / 2 - 45), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", W - 180, D, 100), *BONE), z=H - 100))
    parts.append(s3d.at(s3d.material(s3d.box("frame_threshold", W - 180, D, 40), *STEEL), z=0))
    # armored leaf with viewing slit
    leaf = s3d.at(s3d.material(s3d.box("door_leaf", W - 180, 60, H - 140), *BONE), z=40)
    slit = s3d.at(s3d.box("slit_cut", 220, 120, 60), z=1400)
    parts.append(s3d.cut(leaf, slit))
    parts.append(s3d.at(s3d.material(s3d.box("slit_recess", 220, 20, 60), *DARK), y=20, z=1400))
    # horizontal leather straps
    for i, z in enumerate((300, 700, 1100, 1700)):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{i}", W - 180, 20, 90), *LEATHER), y=-40, z=z))
    # locking wheel
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("locking_wheel", 260, 30), *STEEL), y=-50, z=970, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 90, 60), *STEEL), y=-20, z=970, rx=90))
    return s3d.assembly("c12_bone_armored_door", *parts)
