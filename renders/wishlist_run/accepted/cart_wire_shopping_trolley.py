"""Chrome supermarket shopping cart with lower tray, child seat flap, and casters."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RED = ("plastic", "#C82828")
RUBBER = ("rubber", "#222428")

W, D, H = 580, 960, 1020


def build():
    parts = []
    # Four swivel rubber casters at z=0..90
    with s3d.facets(10):
        for name, cx, cy in [
            ("caster_fl", -220, -380),
            ("caster_fr", 220, -380),
            ("caster_rl", -220, 380),
            ("caster_rr", 220, 380),
        ]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"{name}_wheel", 76, 36), *RUBBER),
                x=cx - 18,
                y=cy,
                z=38,
                ry=90,
            )
            fork = s3d.at(
                s3d.material(s3d.box(f"{name}_fork", 48, 48, 56), *CHROME),
                x=cx,
                y=cy,
                z=64,
            )
            parts.extend([wheel, fork])

    # Tubular A-frame base rails (z=110..160)
    for side, sx in [("l", -220), ("r", 220)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"base_rail_{side}", 24, 880, 24), *CHROME),
            x=sx,
            y=0,
            z=120,
        )
        parts.append(rail)

    # Lower tray (z=144..174)
    lower_tray = s3d.at(
        s3d.material(s3d.box("lower_tray", 440, 820, 30), *CHROME),
        x=0,
        y=0,
        z=144,
    )
    parts.append(lower_tray)

    # Main tapered chrome wire basket (z=320..680)
    basket_outer = s3d.at(
        s3d.material(s3d.box("basket_outer", 520, 880, 360), *CHROME),
        x=0,
        y=0,
        z=320,
    )
    basket_cut = s3d.at(
        s3d.box("basket_cut", 480, 840, 340),
        x=0,
        y=0,
        z=350,
    )
    basket = s3d.cut(basket_outer, basket_cut)
    parts.append(basket)

    # Vertical corner posts connecting base to basket
    for side, sx in [("l", -248), ("r", 248)]:
        for end, sy in [("front", -428), ("rear", 428)]:
            post = s3d.at(
                s3d.material(s3d.box(f"post_{side}_{end}", 20, 20, 220), *CHROME),
                x=sx,
                y=sy,
                z=140,
            )
            parts.append(post)

    # Handle uprights (z=680..996)
    for side, sx in [("l", -248), ("r", 248)]:
        upright = s3d.at(
            s3d.material(s3d.box(f"handle_upright_{side}", 24, 24, 316), *CHROME),
            x=sx,
            y=-428,
            z=680,
        )
        parts.append(upright)

    # Red plastic push handle (z=996..1020)
    push_handle = s3d.at(
        s3d.material(s3d.box("push_handle", 520, 36, 24), *RED),
        x=0,
        y=-428,
        z=996,
    )
    parts.append(push_handle)

    # Articulated child_seat_flap (front wall of basket, 500 x 20 x 320)
    flap_panel = s3d.at(
        s3d.material(s3d.box("child_seat_flap_panel", 500, 20, 320), *CHROME),
        x=0,
        y=-450,
        z=350,
    )
    flap_group = s3d.group("child_seat_flap_group", flap_panel)
    flap_joint = s3d.joint(
        "child_seat_flap",
        flap_group,
        on=s3d.bbox(basket, "-Y-Z"),
        kind="revolute",
        axis="X",
        range=(0, 90),
    )
    parts.append(flap_joint)

    return s3d.assembly("cart_wire_shopping_trolley", *parts)
