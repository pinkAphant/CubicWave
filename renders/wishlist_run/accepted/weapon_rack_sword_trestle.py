"""Samurai & Knight Sword Trestle 960x420x1060 mm seated at z=0: tiered walnut notched rack displaying three horizontal steel longswords with brass crossguards."""
import sand3d as s3d

WALNUT = ("walnut", "#50321E")
STEEL = ("steel", "#CFD8E0")
BRASS = ("brass", "#D8A84E")
GRIP = ("leather", "#2A1E18")


def build():
    parts = []
    # Tiered walnut trestle base (z=0..120)
    parts.append(s3d.at(s3d.material(s3d.box("trestle_foot_l", 120, 420, 60), *WALNUT), x=-400, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trestle_foot_r", 120, 420, 60), *WALNUT), x=400, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trestle_beam", 960, 120, 60), *WALNUT), z=60))
    # Twin notched uprights (z=120..1060)
    for sx in (-400, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 80, 80, 940), *WALNUT), x=sx, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"notch_arm_{sx}", 120, 60, 40), *WALNUT), x=sx, y=-60, z=560))
    # Three horizontal steel longswords resting in the notches
    for i, z in enumerate((220, 420, 620)):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 820, 24, 44), *STEEL), x=40, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"guard_{i}", 24, 120, 120), *BRASS), x=-380, z=z - 38))
        parts.append(s3d.at(s3d.material(s3d.box(f"grip_{i}", 140, 34, 34), *GRIP), x=-460, z=z - 17))
    return s3d.assembly("weapon_rack_sword_trestle", *parts)
