"""Vice City C12 electric teal and chrome beachfront pool cabana pavilion."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
CORAL = ("painted_metal", "#FF5DA2")
SAND = ("concrete", "#F2E3C6")
WATER = ("water", "#29B6F6")


def build():
    parts = []
    # Octagonal pool deck plinth seated at z=0
    with s3d.facets(8):
        deck = s3d.at(s3d.material(s3d.cylinder("pool_deck_plinth", 2200, 120), *SAND), z=0)
        pool = s3d.at(s3d.material(s3d.cylinder("pool_water_inlay", 1400, 40), *WATER), z=100)
        parts.extend([deck, pool])

    # 4 chrome corner columns (z=120..2050)
    with s3d.facets(8):
        for cx, cy in ((-820, -820), (820, -820), (-820, 820), (820, 820)):
            col = s3d.at(s3d.material(s3d.cylinder(f"chrome_col_{cx}_{cy}", 90, 1930), *CHROME), x=cx, y=cy, z=120)
            parts.append(col)

    # Louvered teal side screens (z=120..1420)
    for sx in (-820, 820):
        screen = s3d.at(s3d.material(s3d.box(f"teal_louver_screen_{sx}", 40, 1560, 1300), *TEAL), x=sx, z=120)
        parts.append(screen)

    # Striped coral-and-teal pitched roof (z=2050..2250)
    roof_base = s3d.at(s3d.material(s3d.box("cabana_roof_base", 1800, 1800, 100), *TEAL), z=2050)
    roof_peak = s3d.at(s3d.material(s3d.wedge("cabana_roof_peak", 1800, 1800, 100), *CORAL), z=2150)
    parts.extend([roof_base, roof_peak])

    return s3d.assembly("vice_teal_pool_cabana", *parts)
