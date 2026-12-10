"""Vice City C12 star_island pool cabana seated at z=0: terracotta and ivory stucco beachfront pool cabana pavilion with louvered sides and striped roof."""
import sand3d as s3d

TERRA = ("ceramic", "#C96A4B")
IVORY = ("ceramic", "#F0E9DC")
TEAL = ("painted_metal", "#2A9D8F")
CORAL = ("painted_metal", "#E76F51")
SAND = ("concrete", "#E8D5B7")


def build():
    parts = []
    # Pool deck plinth (1800 x 2200 x 120)
    deck = s3d.at(s3d.material(s3d.box("pool_deck_plinth", 1800, 2200, 120), *SAND), z=0)
    parts.append(deck)

    # Four corner stucco columns (z=120..2050)
    with s3d.facets(8):
        for cx in (-820, 820):
            for cy in (-1020, 1020):
                col = s3d.at(s3d.material(s3d.cylinder(f"stucco_col_{cx}_{cy}", 110, 1930), *IVORY), x=cx, y=cy, z=120)
                parts.append(col)

    # Rear terracotta louvered wall (y=+1020)
    rear_wall = s3d.at(s3d.material(s3d.box("rear_louver_wall", 1640, 60, 1600), *TERRA), y=1020, z=120)
    parts.append(rear_wall)

    # Side louvered screens (x=+-820)
    for sx in (-820, 820):
        side_wall = s3d.at(s3d.material(s3d.box(f"side_louver_{sx}", 60, 1800, 1400), *TERRA), x=sx, z=120)
        parts.append(side_wall)

    # Striped teal & coral pitched roof (z=2050..2250)
    roof_base = s3d.at(s3d.material(s3d.box("roof_teal_base", 1800, 2200, 100), *TEAL), z=2050)
    roof_ridge = s3d.at(s3d.material(s3d.box("roof_coral_ridge", 1800, 1100, 100), *CORAL), z=2150)
    parts.extend([roof_base, roof_ridge])

    return s3d.assembly("vice_star_pool_cabana", *parts)
