"""Stylized low-poly 2-tier steel dumbbell rack with 8 hexagonal dumbbell pairs."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
HEX_DARK = ("steel", "#22262C")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # 4 floor feet seated at z=0
    with s3d.facets(8):
        for i, (fx, fy) in enumerate(((-860, -260), (860, -260), (-860, 260), (860, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rack_foot_{i}", 64, 24), *STEEL), x=fx, y=fy, z=0))

    # 4 vertical upright posts (z=24..880)
    for i, (px, py) in enumerate(((-860, -260), (860, -260), (-860, 260), (860, 260))):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_post_{i}", 56, 56, 856), *STEEL), x=px, y=py, z=24))

    # Lower & upper tier cradle shelves (1850 x 680)
    parts.append(s3d.at(s3d.material(s3d.box("lower_cradle_shelf", 1850, 680, 36), *STEEL), x=0, y=0, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("upper_cradle_shelf", 1850, 680, 36), *STEEL), x=0, y=0, z=560))

    # 8 pairs of faceted hexagonal dumbbells (4 on lower shelf, 4 on upper shelf)
    with s3d.facets(6):
        for tier_idx, dz in enumerate((256, 596)):
            for d_idx in range(4):
                dx = -630 + d_idx * 420
                # Hexagonal weight heads
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hex_head_l_{tier_idx}_{d_idx}", 140, 110), *HEX_DARK), x=dx - 160, y=0, z=dz + 70, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hex_head_r_{tier_idx}_{d_idx}", 140, 110), *HEX_DARK), x=dx + 50, y=0, z=dz + 70, ry=90))
                # Chrome grip handle
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"dumbbell_grip_{tier_idx}_{d_idx}", 36, 100), *CHROME), x=dx - 50, y=0, z=dz + 70, ry=90))

    return s3d.assembly("ev_fitness_combat_dumbbell_tier_rack", *parts)
