"""obs_shopping_cart_rogue — 620 x 1050 x 960 Runaway Bodega Wire Shopping Cart Full of Melons.

Chrome tubular lower frame on 4 caster wheels (z = 0), red plastic handlebar at
z = 960 mm, open wire-cage basket loaded with 3 green/striped watermelons and a
carton of milk, and a hinged rear child-seat fold-out wire gate (gate_flap, 2.5 kg,
revolute X, range=(0, 55)). Rolls unpredictably into the street!
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look

    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values

    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 620, 1050, 960
CHROME_WIRE = ("chrome", "#d8dee9")
CASTER_RUBBER = ("rubber", "#22262a")
HANDLE_RED = ("plastic", "#d92b2b")
MELON_DARK = ("plastic", "#2b6e3f")
MELON_LIGHT = ("plastic", "#74c69d")
MILK_WHITE = ("plastic", "#f8f9fa")
MILK_BLUE = ("plastic", "#0077b6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 26.0, "gate_flap": 2.5},
    "colliderMode": "box",
    "root_extras": {
        "obstacleRole": "obs_shopping_cart_rogue",
        "tripImpulseNs": 175.0,
        "crashEffect": "tangle_wheels_melon_splat",
    },
}


def build():
    # Overall bounds: X in [-310, +310] = 620 mm, Y in [-525, +525] = 1050 mm, Z in [0, 960] = 960 mm
    # 4 rubber caster wheels touching floor z = 0..110 mm
    w_fl = s3d.at(s3d.box("caster_fl", 42, 110, 110), x=-265, y=-430, z=0)
    w_fr = s3d.at(s3d.box("caster_fr", 42, 110, 110), x=265, y=-430, z=0)
    w_rl = s3d.at(s3d.box("caster_rl", 42, 110, 110), x=-280, y=380, z=0)
    w_rr = s3d.at(s3d.box("caster_rr", 42, 110, 110), x=280, y=380, z=0)
    casters = s3d.material(s3d.join(w_fl, w_fr, w_rl, w_rr), *CASTER_RUBBER)

    # Chrome tubular lower chassis rails & wire-cage basket (X in [-310, +310], Y in [-525, +440])
    rail_l = s3d.at(s3d.box("body", 38, 920, 38), x=-291, y=-35, z=110)
    rail_r = s3d.at(s3d.box("chassis_rail_r", 38, 920, 38), x=291, y=-35, z=110)
    cross_front = s3d.at(s3d.box("chassis_front", 580, 44, 38), x=0, y=-503, z=110)
    cross_rear = s3d.at(s3d.box("chassis_rear", 620, 44, 38), x=0, y=418, z=110)

    # Upright rear handlebar stanchions rising from z = 110 to z = 930 mm
    upright_l = s3d.at(s3d.box("upright_l", 38, 42, 820), x=-291, y=420, z=110)
    upright_r = s3d.at(s3d.box("upright_r", 38, 42, 820), x=291, y=420, z=110)
    basket_strut_fl = s3d.at(s3d.box("strut_fl", 36, 36, 660), x=-274, y=-480, z=148)
    basket_strut_fr = s3d.at(s3d.box("strut_fr", 36, 36, 660), x=274, y=-480, z=148)

    # Wire basket floor deck (z = 310..346 mm) and 3 horizontal perimeter wire hoops
    basket_floor = s3d.at(s3d.box("basket_floor", 580, 880, 36), x=0, y=-60, z=310)
    hoop_mid_l = s3d.at(s3d.box("hoop_mid_l", 28, 900, 28), x=-288, y=-50, z=540)
    hoop_mid_r = s3d.at(s3d.box("hoop_mid_r", 28, 900, 28), x=288, y=-50, z=540)
    hoop_mid_f = s3d.at(s3d.box("hoop_mid_f", 580, 28, 28), x=0, y=-511, z=540)

    hoop_top_l = s3d.at(s3d.box("hoop_top_l", 34, 925, 34), x=-293, y=-45, z=780)
    hoop_top_r = s3d.at(s3d.box("hoop_top_r", 34, 925, 34), x=293, y=-45, z=780)
    hoop_top_f = s3d.at(s3d.box("hoop_top_f", 586, 34, 34), x=0, y=-508, z=780)

    # Vertical wire ribs along basket sides
    v_rib_l1 = s3d.at(s3d.box("v_rib_l1", 22, 24, 470), x=-288, y=-260, z=330)
    v_rib_l2 = s3d.at(s3d.box("v_rib_l2", 22, 24, 470), x=-288, y=40, z=330)
    v_rib_r1 = s3d.at(s3d.box("v_rib_r1", 22, 24, 470), x=288, y=-260, z=330)
    v_rib_r2 = s3d.at(s3d.box("v_rib_r2", 22, 24, 470), x=288, y=40, z=330)

    chrome_frame = s3d.join(
        rail_l, rail_r, cross_front, cross_rear,
        upright_l, upright_r, basket_strut_fl, basket_strut_fr,
        basket_floor, hoop_mid_l, hoop_mid_r, hoop_mid_f,
        hoop_top_l, hoop_top_r, hoop_top_f,
        v_rib_l1, v_rib_l2, v_rib_r1, v_rib_r2,
    )
    s3d.material(chrome_frame, *CHROME_WIRE)

    # Red plastic push handlebar at rear (+Y = +525 mm) and top (Z = 960 mm), plus front corner bumpers
    push_handle = s3d.at(s3d.box("push_handlebar", 620, 56, 56), x=0, y=497, z=904)
    handle_arm_l = s3d.at(s3d.box("handle_arm_l", 44, 110, 44), x=-288, y=455, z=904)
    handle_arm_r = s3d.at(s3d.box("handle_arm_r", 44, 110, 44), x=288, y=455, z=904)
    bumper_fl = s3d.at(s3d.box("bumper_fl", 56, 48, 80), x=-282, y=-501, z=745)
    bumper_fr = s3d.at(s3d.box("bumper_fr", 56, 48, 80), x=282, y=-501, z=745)
    red_trim = s3d.material(
        s3d.join(push_handle, handle_arm_l, handle_arm_r, bumper_fl, bumper_fr),
        *HANDLE_RED,
    )

    # 3 oversized green/striped watermelons tumbling inside the wire basket
    m1_base = s3d.at(s3d.box("melon_1_base", 240, 290, 230), x=-110, y=-260, z=346)
    m2_base = s3d.at(s3d.box("melon_2_base", 250, 270, 240), x=120, y=-130, z=346)
    m3_base = s3d.at(s3d.box("melon_3_base", 230, 260, 220), x=-20, y=-200, z=560)
    melons_dark = s3d.material(s3d.join(m1_base, m2_base, m3_base), *MELON_DARK)

    m1_stripe = s3d.at(s3d.box("melon_1_stripe", 248, 120, 150), x=-110, y=-260, z=386)
    m2_stripe = s3d.at(s3d.box("melon_2_stripe", 130, 278, 160), x=120, y=-130, z=386)
    m3_stripe = s3d.at(s3d.box("melon_3_stripe", 238, 110, 140), x=-20, y=-200, z=600)
    melons_light = s3d.material(s3d.join(m1_stripe, m2_stripe, m3_stripe), *MELON_LIGHT)

    # Half-gallon bodega milk carton wedged beside the melons
    milk_body = s3d.material(
        s3d.at(s3d.box("milk_carton_body", 140, 140, 260), x=150, y=130, z=346),
        *MILK_WHITE,
    )
    milk_top = s3d.material(
        s3d.at(s3d.box("milk_carton_gable", 144, 144, 80), x=150, y=130, z=606),
        *MILK_BLUE,
    )

    # Hinged rear child-seat fold-out wire gate (gate_flap, 2.5 kg, revolute X, range=(0, 55))
    gate_wire = s3d.material(
        s3d.join(
            s3d.at(s3d.box("gate_panel", 520, 28, 390), x=0, y=385, z=380),
            s3d.at(s3d.box("gate_seat_flap", 460, 140, 26), x=0, y=315, z=430),
        ),
        *CHROME_WIRE,
    )
    gate_seat_pad = s3d.material(
        s3d.at(s3d.box("gate_red_pad", 420, 110, 32), x=0, y=315, z=440),
        *HANDLE_RED,
    )
    gate_group = s3d.group("gate_flap_grp", gate_wire, gate_seat_pad)
    s3d.joint(
        "gate_flap",
        gate_group,
        on=s3d.bbox(chrome_frame, "-Z"),
        kind="revolute",
        axis="X",
        range=(0, 55),
    )

    return s3d.assembly(
        "obs_shopping_cart_rogue",
        chrome_frame,
        casters,
        red_trim,
        melons_dark,
        melons_light,
        milk_body,
        milk_top,
        gate_group,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/obs_shopping_cart_rogue.glb")
