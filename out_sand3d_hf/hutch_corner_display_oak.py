"""Corner oak china display hutch cabinet."""
import sand3d as s3d

OAK = ("oak", "#A47647")
GLASS = ("glass", "#D8EAF0")
BRASS = ("brass", "#C89B42")


def _pent_poly(inset=0):
    return s3d.poly([
        (-420 + inset, 420 - inset),
        (420 - inset, 420 - inset),
        (420 - inset, -420 + inset),
        (160, -420 + inset),
        (-420 + inset, 160),
    ])


def build():
    parts = []

    # Pentagonal oak carcass: base, mid deck, top crown, +X/+Y back walls
    base_plinth = s3d.at(
        s3d.material(s3d.extrude("corner_base_plinth", _pent_poly(), 60), *OAK),
        z=0,
    )
    mid_deck = s3d.at(
        s3d.material(s3d.extrude("corner_mid_deck", _pent_poly(), 28), *OAK),
        z=820,
    )
    top_crown = s3d.at(
        s3d.material(s3d.extrude("corner_top_crown", _pent_poly(), 80), *OAK),
        z=1880,
    )
    back_y = s3d.at(
        s3d.material(s3d.box("corner_back_y", 824, 24, 1812), *OAK),
        x=0,
        y=404,
        z=64,
    )
    back_x = s3d.at(
        s3d.material(s3d.box("corner_back_x", 24, 800, 1812), *OAK),
        x=404,
        y=-12,
        z=64,
    )
    front_stile_l = s3d.at(
        s3d.material(s3d.box("front_stile_left", 40, 260, 1820), *OAK),
        x=-396,
        y=280,
        z=60,
    )
    front_stile_r = s3d.at(
        s3d.material(s3d.box("front_stile_right", 260, 40, 1820), *OAK),
        x=280,
        y=-396,
        z=60,
    )
    parts.extend([base_plinth, mid_deck, top_crown, back_y, back_x, front_stile_l, front_stile_r])

    # Interior shelves
    for idx, sz in enumerate((420, 1160, 1500)):
        shelf = s3d.at(
            s3d.material(s3d.extrude(f"corner_shelf_{idx}", _pent_poly(30), 20), *OAK),
            z=sz,
        )
        parts.append(shelf)

    # Lower solid paneled oak door across 45-deg front (-130, -130)
    low_panel = s3d.at(
        s3d.material(s3d.box("lower_oak_door", 780, 28, 750), *OAK),
        x=-130,
        y=-130,
        z=64,
        rz=-45,
    )
    low_knob = s3d.at(
        s3d.material(s3d.box("lower_door_knob", 18, 40, 44), *BRASS),
        x=60,
        y=-320,
        z=680,
        rz=-45,
    )
    low_group = s3d.group("lower_door_group", low_panel, low_knob)

    # Upper mullioned glass door
    up_stile_l = s3d.at(
        s3d.material(s3d.box("upper_stile_l", 56, 28, 1020), *OAK),
        x=-376,
        y=116,
        z=852,
        rz=-45,
    )
    up_stile_r = s3d.at(
        s3d.material(s3d.box("upper_stile_r", 56, 28, 1020), *OAK),
        x=116,
        y=-376,
        z=852,
        rz=-45,
    )
    up_rail_t = s3d.at(
        s3d.material(s3d.box("upper_rail_t", 640, 28, 56), *OAK),
        x=-130,
        y=-130,
        z=1812,
        rz=-45,
    )
    up_rail_b = s3d.at(
        s3d.material(s3d.box("upper_rail_b", 640, 28, 56), *OAK),
        x=-130,
        y=-130,
        z=856,
        rz=-45,
    )
    up_glass = s3d.at(
        s3d.material(s3d.box("upper_door_glass", 640, 12, 908), *GLASS),
        x=-130,
        y=-130,
        z=908,
        rz=-45,
    )
    up_group = s3d.group("upper_door_group", up_stile_l, up_stile_r, up_rail_t, up_rail_b, up_glass)

    j_low = s3d.joint(
        "lower_door",
        low_group,
        on=s3d.bbox(front_stile_l, "+X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 100),
    )
    j_up = s3d.joint(
        "upper_door",
        up_group,
        on=s3d.bbox(front_stile_l, "+X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 100),
    )

    return s3d.assembly("hutch_corner_display_oak", *parts, j_low, j_up)
