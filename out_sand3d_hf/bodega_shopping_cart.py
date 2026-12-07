"""bodega_shopping_cart — 580x1020x980 mm tubular-steel shopping cart with child seat."""
import sand3d as s3d

CHROME = ("chrome", "#D0D6DC")
RUBBER = ("rubber", "#1D1F22")
RED = ("glossy_plastic", "#D6342C")


def build():
    parts = []
    # 4 casters with vertical stem wires up to the chassis rails
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy, tag in ((-1, "f"), (1, "r")):
                x, y = sx * 235, sy * 435
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"caster_{tag}_{'l' if sx < 0 else 'r'}", 110, 100),
                           x=x, y=y, z=0), *RUBBER))
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"caster_stem_{tag}_{'l' if sx < 0 else 'r'}", 40, 40, 245),
                           x=x, y=y, z=50), *CHROME))

    # lower L-chassis rails + cross bars
    with s3d.facets(8):
        for sx, tag in ((-1, "l"), (1, "r")):
            rail = s3d.wire(f"chassis_rail_{tag}",
                            [(sx * 235, -435, 250), (sx * 235, -435, 380),
                             (sx * 235, 432, 295)], 18)
            parts.append(s3d.material(rail, *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("chassis_cross_bar", 18, 470), x=-235, y=-435, z=260, ry=90), *CHROME))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("lower_tray_bar", 16, 470), x=-235, y=300, z=315, ry=90), *CHROME))

    # tapered open basket: bottom frame (wide, low) + top frame (narrow, high)
    with s3d.facets(8):
        fbot = s3d.wire("basket_frame_bot",
                        [(-265, -420, 450), (265, -420, 450), (265, 410, 450),
                         (-265, 410, 450), (-265, -420, 450)], 24)
        parts.append(s3d.material(fbot, *CHROME))
        ftop = s3d.wire("basket_frame_top",
                        [(-230, -420, 925), (230, -420, 925), (230, 410, 925),
                         (-230, 410, 925), (-230, -420, 925)], 24)
        parts.append(s3d.material(ftop, *CHROME))
        # horizontal ribs along the front and back faces
        for i in range(1, 5):
            zc = 450 + i * 95
            f = (zc - 450) / 475
            wd = 530 - 70 * f
            parts.append(s3d.material(
                s3d.wire(f"basket_hrib_f_{i}", [(-wd / 2, -420, zc), (wd / 2, -420, zc)], 12), *CHROME))
        parts.append(s3d.material(
            s3d.wire("basket_hrib_b_1", [(-257, 410, 545), (257, 410, 545)], 12), *CHROME))
        parts.append(s3d.material(
            s3d.wire("basket_hrib_b_2", [(-230, 410, 925), (230, 410, 925)], 12), *CHROME))
        # vertical ribs up the front face
        for i in range(1, 6):
            xc = -212 + i * 84
            parts.append(s3d.material(
                s3d.wire(f"basket_vrib_{i}", [(xc, -420, 450), (xc * 0.87, -420, 918)], 12), *CHROME))
        # corner posts + push handle
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.material(
                s3d.wire(f"basket_post_f_{tag}", [(sx * 265, -420, 450), (sx * 230, -420, 925)], 20), *CHROME))
            parts.append(s3d.material(
                s3d.wire(f"basket_post_b_{tag}", [(sx * 265, 410, 450), (sx * 230, 410, 925)], 20), *CHROME))
            parts.append(s3d.material(
                s3d.wire(f"handle_stem_{tag}", [(sx * 228, -420, 918), (sx * 235, -430, 1007)], 18), *CHROME))
            guard = s3d.at(s3d.box(f"corner_guard_{tag}", 44, 44, 80), x=sx * 228, y=-420, z=860)
            parts.append(s3d.material(guard, *RED))
        # diagonal supports tying the basket down to the chassis rails
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.material(
                s3d.wire(f"basket_support_f_{tag}", [(sx * 265, -420, 450), (sx * 236, -433, 330)], 16), *CHROME))
            parts.append(s3d.material(
                s3d.wire(f"basket_support_b_{tag}", [(sx * 265, 410, 450), (sx * 240, 432, 310)], 16), *CHROME))
        parts.append(s3d.material(
            s3d.wire("push_handle", [(-235, -430, 1007), (235, -430, 1007)], 26), *CHROME))

    # folding child-seat rear flap hinged on the top back frame rail
    flap = s3d.at(s3d.box("child_seat_flap_panel", 400, 12, 200), y=410, z=716)
    flap = s3d.material(flap, *RED)
    leaf = s3d.group("child_seat_leaf", flap)
    s3d.joint("child_seat_flap", leaf, on=s3d.bbox(ftop, "+Y-Z"),
              kind="revolute", axis="X", range=(0, 85))
    parts.append(leaf)

    return s3d.assembly("bodega_shopping_cart", *parts)
