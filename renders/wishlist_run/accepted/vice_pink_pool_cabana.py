"""Vice City C12 ocean_pink pool cabana seated at z=0: pastel flamingo pink (#f294b0) and crisp white stucco (#f4f4f6) beachfront pool cabana pavilion with louvered sides and striped roof. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PINK = ("painted_metal", "#F294B0")
WHITE = ("painted_metal", "#F4F4F6")
TEAL = ("painted_metal", "#2A9D8F")
CORAL = ("painted_metal", "#E76F51")
CONCRETE = ("concrete", "#D8D4CC")


def build():
    parts = []
    # Square concrete deck pad (1800 x 1800 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("cabana_deck", 1800, 1800, 120), *CONCRETE), z=0))

    # Four corner stucco columns (220 x 220 x 1930) at z=120..2050
    with s3d.facets(8):
        for cx in (-780, 780):
            for cy in (-780, 780):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"col_{cx}_{cy}", 220, 1930), *WHITE), x=cx, y=cy, z=120))

    # Rear & side louvered pink slat screens (z=120..1420)
    for i in range(6):
        sz = 220 + i * 210
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_back_{i}", 1560, 40, 120), *PINK), y=780, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_left_{i}", 40, 1560, 120), *PINK), x=-780, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_right_{i}", 40, 1560, 120), *PINK), x=780, z=sz))

    # Striped white-and-pink pitched roof (z=2050..2250)
    parts.append(s3d.at(s3d.material(s3d.box("roof_white", 1800, 2200, 100), *WHITE), z=2050))
    parts.append(s3d.at(s3d.material(s3d.box("roof_stripe_1", 1800, 320, 20), *PINK), y=-720, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("roof_stripe_2", 1800, 320, 20), *PINK), y=0, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("roof_stripe_3", 1800, 320, 20), *PINK), y=720, z=2150))

    return s3d.assembly("vice_pink_pool_cabana", *parts)
