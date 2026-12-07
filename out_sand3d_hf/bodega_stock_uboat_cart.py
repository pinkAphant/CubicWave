"""Narrow steel supermarket U-boat stockroom flatbed cart with 6 wheels and cartons."""
import sand3d as s3d

STEEL = ("brushed_steel", "#7A828A")
CHROME = ("chrome", "#C8D0D8")
RUBBER = ("rubber", "#1D1F22")
PINE_BOX = ("pine", "#C69A64")
CARTON_TAN = ("pine", "#B48652")

W, D, H = 460, 1520, 1480


def build():
    parts = []
    # 6 black rubber wheels at z=0 .. 160 (2 center d=160, 4 corner casters d=110, facets(10))
    with s3d.facets(10):
        for side, wx in (("left", -196), ("right", 160)):
            cw = s3d.at(
                s3d.material(s3d.cylinder(f"center_wheel_{side}", 160, 36), *RUBBER),
                x=wx, y=0, z=80, ry=90,
            )
            parts.append(cw)
        for idx, (wx, wy) in enumerate(((-190, -580), (156, -580), (-190, 580), (156, 580))):
            fork = s3d.at(s3d.material(s3d.box(f"caster_fork_{idx+1}", 42, 42, 62), *STEEL), x=wx + 17, y=wy, z=104)
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"corner_caster_{idx+1}", 110, 34), *RUBBER),
                x=wx, y=wy, z=55, ry=90,
            )
            parts.extend([fork, wheel])

    # Dark brushed_steel low deck plate (460 x 1480 x 40 at z=160..200)
    deck = s3d.at(s3d.material(s3d.box("uboat_deck_plate", 460, 1480, 40), *STEEL), x=0, y=0, z=160)
    parts.append(deck)

    # Tall tubular chrome U-frame push handles rising at both narrow ends to z=1480
    with s3d.facets(8):
        for end_name, ey in (("front", -742), ("back", 742)):
            for side, hx in (("left", -190), ("right", 190)):
                upright = s3d.at(
                    s3d.material(s3d.cylinder(f"u_handle_{end_name}_{side}", 32, 1280), *CHROME),
                    x=hx, y=ey, z=188,
                )
                parts.append(upright)
            top_bar = s3d.at(
                s3d.material(s3d.cylinder(f"u_handle_top_{end_name}", 32, 412), *CHROME),
                x=-206, y=ey, z=1464, ry=90,
            )
            mid_bar = s3d.at(
                s3d.material(s3d.cylinder(f"u_handle_mid_{end_name}", 24, 404), *CHROME),
                x=-202, y=ey, z=840, ry=90,
            )
            parts.extend([top_bar, mid_bar])

    # 3 stacked tan pine freight cartons on deck
    c1 = s3d.at(s3d.material(s3d.box("freight_carton_1", 400, 520, 320), *PINE_BOX), x=0, y=-320, z=200)
    c2 = s3d.at(s3d.material(s3d.box("freight_carton_2", 380, 460, 280), *CARTON_TAN), x=0, y=280, z=200)
    c3 = s3d.at(s3d.material(s3d.box("freight_carton_3", 340, 400, 260), *PINE_BOX), x=0, y=-280, z=520)
    parts.extend([c1, c2, c3])

    return s3d.assembly("bodega_stock_uboat_cart", *parts)
