"""Supermarket aisle end-cap snack display unit seated at z=0."""
import sand3d as s3d

DARK_RED = ("painted_metal", "#9E2A2B")
STEEL = ("brushed_steel", "#C4CACF")
YELLOW = ("plastic", "#F2C94C")
BAG_COLORS = ["#F4B942", "#D93829", "#2E86C1", "#27AE60"]


def build():
    # Base plinth and back panel
    plinth = s3d.at(s3d.material(s3d.box("base_plinth", 1100, 520, 160), *DARK_RED), z=0)
    back = s3d.at(s3d.material(s3d.box("back_panel", 1100, 30, 1460), *DARK_RED), y=245, z=160)
    header = s3d.at(s3d.material(s3d.box("promo_header", 1100, 40, 160), *YELLOW), y=240, z=1620)
    parts = [plinth, back, header]

    # 4 wire-lip brushed_steel shelves loaded with puffy chip-bag pillows
    for iz, z_shelf in enumerate((380, 690, 1000, 1310)):
        shelf = s3d.at(
            s3d.material(s3d.box(f"wire_shelf_{iz}", 1060, 400, 22), *STEEL),
            y=30,
            z=z_shelf,
        )
        lip = s3d.at(
            s3d.material(s3d.box(f"shelf_lip_{iz}", 1052, 14, 34), *STEEL),
            y=-166,
            z=z_shelf + 14,
        )
        parts.extend([shelf, lip])
        for ib in range(4):
            bx = -360 + ib * 240
            bag = s3d.at(
                s3d.material(
                    s3d.box(f"chip_bag_{iz}_{ib}", 180, 110, 210),
                    "glossy_plastic",
                    BAG_COLORS[(ib + iz) % 4],
                ),
                x=bx,
                y=0,
                z=z_shelf + 22,
                rx=8,
            )
            parts.append(bag)

    return s3d.assembly("bodega_gondola_endcap_chips", *parts)
