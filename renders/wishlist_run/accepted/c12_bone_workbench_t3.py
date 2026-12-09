"""Rust C12 bone skin workbench t3 seated at z=0: bleached bone (#d9d2c5) and driedleather (#5a3825) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BONE = ("birch", "#d9d2c5")
LEATHER = ("leather", "#5a3825")
STEEL = ("steel", "#34383e")
LAMP = ("light", "#ffd878")
PIECE_META = {"dynamic_root": True, "root_node": "body", "mass_kg": {"body": 95.0}, "colliderMode": "box", "no_collider": ["lamp_glow"]}
def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 70, 70, 820), *STEEL), x=sx * 700, y=sy * 300, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1400, 600, 40), *LEATHER), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("body", 1500, 700, 60), *BONE), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1400, 40, 620), *LEATHER), y=330, z=880))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_base", 180, 120), *STEEL), x=-520, y=-220, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_jaw", 120, 180), *STEEL), x=-520, y=-220, z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_post", 40, 620), *STEEL), x=560, y=220, z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_arm", 36, 420), *STEEL), x=560, y=220, z=1460, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_glow", 180, 60), *LAMP), x=160, y=220, z=1400))
    return s3d.assembly("c12_bone_workbench_t3", *parts)
