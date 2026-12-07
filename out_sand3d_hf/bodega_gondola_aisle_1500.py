"""Half-bay 1.5 m double-sided bodega grocery aisle gondola seated at z=0."""
import sand3d as s3d

CREAM = ("painted_metal", "#E8E2D4")
RED = ("plastic", "#C9382E")
PROD_COLORS = ["#E63946", "#3B82C4", "#F4B942", "#2A9D8F", "#9B5DE5", "#E88438"]


def build():
    # Base deck (z=0..160) and center pegboard spine (z=160..1750)
    base_deck = s3d.at(
        s3d.material(s3d.box("gondola_base_deck", 1500, 1000, 160), *CREAM),
        z=0,
    )
    spine = s3d.at(
        s3d.material(s3d.box("pegboard_spine", 1480, 60, 1590), *CREAM),
        z=160,
    )
    parts = [base_deck, spine]

    # 3 shelf tiers per side with red plastic edge price rails
    for z_shelf in (520, 940, 1360):
        for sy in (-1, 1):
            shelf = s3d.at(
                s3d.material(s3d.box(f"shelf_{sy}_{z_shelf}", 1480, 420, 24), *CREAM),
                y=sy * 240,
                z=z_shelf,
            )
            rail = s3d.at(
                s3d.material(s3d.box(f"price_rail_{sy}_{z_shelf}", 1480, 16, 28), *RED),
                y=sy * 452,
                z=z_shelf - 2,
            )
            parts.extend([shelf, rail])

    # Stocked with grouped cereal cartons, tin can cylinders, and snack box blocks
    for sy in (-1, 1):
        for iz, z_item in enumerate((160, 544, 964, 1384)):
            for ix in range(4):
                px = -520 + ix * 345
                py = sy * 250
                hex_c = PROD_COLORS[(ix + iz + (0 if sy < 0 else 2)) % len(PROD_COLORS)]
                if (ix + iz) % 2 == 0:
                    item = s3d.at(
                        s3d.material(s3d.box(f"cereal_box_{sy}_{iz}_{ix}", 220, 140, 280), "plastic", hex_c),
                        x=px,
                        y=py,
                        z=z_item,
                    )
                    parts.append(item)
                else:
                    with s3d.facets(8):
                        can = s3d.at(
                            s3d.material(s3d.cylinder(f"tin_can_{sy}_{iz}_{ix}", 130, 190), "plastic", hex_c),
                            x=px,
                            y=py,
                            z=z_item,
                        )
                    parts.append(can)

    return s3d.assembly("bodega_gondola_aisle_1500", *parts)
