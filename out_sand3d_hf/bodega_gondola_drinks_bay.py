"""Single-sided wall-back beverage aisle shelf bay seated at z=0."""
import sand3d as s3d

GREY = ("painted_metal", "#4B525A")
RED = ("plastic", "#C9382E")
BOTTLE_COLORS = ["#C62828", "#1565C0", "#2E7D32", "#EF6C00"]


def build():
    # Steel uprights, back panel, and reinforced base deck (uprights/back rest on base_deck at z=160)
    post_l = s3d.at(s3d.material(s3d.box("upright_l", 60, 60, 1690), *GREY), x=-720, y=280, z=160)
    post_r = s3d.at(s3d.material(s3d.box("upright_r", 60, 60, 1690), *GREY), x=720, y=280, z=160)
    back = s3d.at(s3d.material(s3d.box("back_panel", 1380, 20, 1690), *GREY), y=290, z=160)
    base = s3d.at(s3d.material(s3d.box("base_deck", 1500, 620, 160), *GREY), z=0)
    parts = [post_l, post_r, back, base]

    # Stacked 12-pack soda carton boxes at z=160..600
    for ix in range(3):
        bx = -460 + ix * 460
        pack_bot = s3d.at(
            s3d.material(s3d.box(f"soda_12pack_bot_{ix}", 380, 420, 190), "plastic", BOTTLE_COLORS[ix]),
            x=bx,
            y=20,
            z=160,
        )
        pack_top = s3d.at(
            s3d.material(s3d.box(f"soda_12pack_top_{ix}", 380, 420, 190), "plastic", BOTTLE_COLORS[(ix + 1) % 4]),
            x=bx,
            y=20,
            z=350,
        )
        parts.extend([pack_bot, pack_top])

    # 3 upper shelves stocked with chunky 2-liter glossy_plastic bottle cylinders
    for iz, z_shelf in enumerate((720, 1100, 1480)):
        shelf = s3d.at(s3d.material(s3d.box(f"shelf_{iz}", 1460, 520, 24), *GREY), y=20, z=z_shelf)
        strip = s3d.at(s3d.material(s3d.box(f"price_strip_{iz}", 1460, 16, 28), *RED), y=-242, z=z_shelf - 2)
        parts.extend([shelf, strip])
        with s3d.facets(8):
            for ib in range(6):
                bx = -550 + ib * 220
                bottle = s3d.at(
                    s3d.material(s3d.cylinder(f"bottle_2l_{iz}_{ib}", 120, 290), "glossy_plastic", BOTTLE_COLORS[(ib + iz) % 4]),
                    x=bx,
                    y=-40,
                    z=z_shelf + 24,
                )
                parts.append(bottle)

    return s3d.assembly("bodega_gondola_drinks_bay", *parts)
