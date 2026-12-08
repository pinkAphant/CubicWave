"""Bamboo festival archway with 16 hanging red ribbon lanterns."""
import sand3d as s3d

BAMBOO = ("pine", "#A6894E")
RED = ("fabric", "#D62626")
GOLD = ("fabric", "#E8C547")


def build():
    parts = []
    # Twin bamboo pole trusses seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_pole_{side}", 110, 110, 2180), *BAMBOO), x=sx * 1040, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_foot_{side}", 180, 180, 60), *BAMBOO), x=sx * 1040, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_brace_{side}", 420, 70, 70), *BAMBOO), x=sx * 860, z=1780, ry=sx * 38))

    # Lashed top beam and crown arch
    parts.append(s3d.at(s3d.material(s3d.box("arch_top_beam", 2200, 120, 120), *BAMBOO), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown_bar", 1400, 90, 90), *BAMBOO), z=2020))

    # 16 hanging red ribbon lanterns (8 per side)
    with s3d.facets(6):
        for i in range(8):
            lx = -920 + i * 264
            drop = 260 + (i % 3) * 90
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_cord_{i}", 16, 140), *BAMBOO), x=lx, z=2180 - drop - 140))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_body_{i}", 110, 150), *RED), x=lx, z=2180 - drop - 290))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lantern_cap_{i}", 120, 24), *GOLD), x=lx, z=2180 - drop - 140))

    return s3d.assembly("wf_lny_bamboo_wish_arch", *parts)
