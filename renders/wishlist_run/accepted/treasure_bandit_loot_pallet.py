"""Bandit loot pallet with sacks, crate, and spilled gold bars."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
CRATE_PINE = ("pine", "#9C7246")
FABRIC = ("fabric", "#B8A47C")
GOLD = ("brass", "#E0B43E")


def build():
    parts = []
    for sy in (-380, 0, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_runner_{sy}", 1100, 90, 110), *PINE), y=sy, z=0))
    for sx in (-480, -240, 0, 240, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"pallet_deck_{sx}", 120, 920, 28), *PINE), x=sx, z=110))

    with s3d.facets(8):
        for i, (sx, sy, d) in enumerate(((-260, -180, 340), (80, -220, 300), (-180, 160, 320), (180, 140, 280))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"loot_sack_{i}", d), *FABRIC), x=sx, y=sy, z=138))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sack_tie_{i}", 90, 40), *FABRIC), x=sx, y=sy, z=138 + d - 20))

    crate = s3d.at(s3d.material(s3d.box("loot_crate", 420, 420, 420), *CRATE_PINE), x=300, y=180, z=138)
    parts.append(crate)

    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((-420, -320), (-320, -360), (420, -260), (360, -340))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gold_bar_{i}", 110, 48), *GOLD), x=sx, y=sy, z=138))

    return s3d.assembly("treasure_bandit_loot_pallet", *parts)
