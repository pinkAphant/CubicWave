"""veh_derby_cardboard_rocket_1p — 1180 x 2500 x 1100 "Appliance Box Apollo" Cardboard Rocket Soapbox.

Variation 7 (Aero Wedge / Backyard Rocket Class): Oversized corrugated refrigerator cardboard box
and duct-tape fuselage bolted onto a 2x4 pine pallet chassis (Y in [-1250, +1250] = 2500 mm),
pointed 12-gon red nose cone at the front, duct-tape seams, twin cardboard dorsal tail fins +
foil trash-can thruster nozzle at the rear reaching exact z = 1100 mm, 4 derby wheels (d = 380 mm,
outer X in [-590, +590] = 1180 mm, floor z = 0), and an arcade flight-yoke steering wheel
(steer_spin, 3.2 kg, revolute Z, 0..90 deg).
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

W, L, H = 1180, 2500, 1100
CARDBOARD = ("pine", "#b88a58")
DUCT_TAPE = ("brushed_steel", "#a4acb4")
ROCKET_RED = ("painted_metal", "#d42c24")
PINE = ("pine", "#c88a48")
TIRE = ("rubber", "#1d2228")
CHECKER_BLUE = ("painted_metal", "#2864b8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 74.0, "steer_spin": 3.2},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_cardboard_rocket_1p",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.28, -0.22]},
            {"role": "foot_l", "pos": [-0.16, 0.20, 0.45]},
            {"role": "foot_r", "pos": [0.16, 0.20, 0.45]},
            {"role": "hand_l", "pos": [-0.16, 0.62, 0.22]},
            {"role": "hand_r", "pos": [0.16, 0.62, 0.22]},
        ],
    },
}


def build():
    # Corrugated appliance-box fuselage & dorsal rocket tail fin reaching exact z = 1100 mm
    plank = s3d.at(s3d.box("body", 760, 2240, 60), x=0, y=80, z=156)
    box_hull = s3d.chamfer(s3d.at(s3d.box("fridge_box", 740, 1900, 340), x=0, y=40, z=216), 24)
    cockpit_cut = s3d.at(s3d.box("cockpit_cut", 620, 880, 280), x=0, y=120, z=290)
    hop_cut = s3d.at(s3d.box("hop_cut", 840, 740, 200), x=0, y=140, z=370)
    hull = s3d.cut(box_hull, cockpit_cut, hop_cut)
    seat_back = s3d.at(s3d.box("cardboard_seatback", 560, 56, 380), x=0, y=500, z=240)
    dorsal_fin = s3d.chamfer(s3d.at(s3d.box("dorsal_fin", 48, 560, 544), x=0, y=860, z=556), 12)
    wing_l = s3d.at(s3d.box("delta_wing_l", 180, 580, 36), x=-450, y=720, z=320)
    wing_r = s3d.at(s3d.box("delta_wing_r", 180, 580, 36), x=450, y=720, z=320)
    steer_col = s3d.at(s3d.box("steer_col", 70, 70, 350), x=0, y=-220, z=240)
    body = s3d.join(plank, hull, seat_back, dorsal_fin, wing_l, wing_r, steer_col)
    s3d.material(body, *CARDBOARD)

    # Stepped red rocket nose cone reaching Y = -1250 and rear red thruster rings
    cone_1 = s3d.at(s3d.extrude("cone_base", s3d.polygon(12, 520), 180),
                    rx=90, x=0, y=-910, z=380)
    cone_2 = s3d.at(s3d.extrude("cone_mid", s3d.polygon(12, 340), 110),
                    rx=90, x=0, y=-1090, z=380)
    cone_tip = s3d.at(s3d.extrude("cone_tip", s3d.polygon(12, 160), 50),
                      rx=90, x=0, y=-1200, z=380)
    fin_tip = s3d.at(s3d.box("fin_flash", 60, 320, 80), x=0, y=920, z=H - 80)
    red_parts = s3d.join(cone_1, cone_2, cone_tip, fin_tip)
    s3d.material(red_parts, *ROCKET_RED)

    # Silver duct-tape reinforcement straps, aluminum-foil trash-can thruster bell (Y = +1250), and axles
    tape_f = s3d.at(s3d.box("duct_tape_f", 764, 80, 356), x=0, y=-480, z=212)
    tape_r = s3d.at(s3d.box("duct_tape_r", 764, 80, 356), x=0, y=680, z=212)
    thruster = s3d.at(s3d.extrude("foil_thruster", s3d.polygon(12, 420), 250),
                      rx=90, x=0, y=1250, z=410)
    axle_f = s3d.at(s3d.box("axle_f", 1040, 48, 48), x=0, y=-740, z=166)
    axle_r = s3d.at(s3d.box("axle_r", 1040, 48, 48), x=0, y=780, z=166)
    duct = s3d.join(tape_f, tape_r, thruster, axle_f, axle_r)
    s3d.material(duct, *DUCT_TAPE)

    # Blue milk-crate seat cushion inside cardboard cockpit
    seat = s3d.at(s3d.box("astronaut_seat", 500, 420, 64), x=0, y=220, z=240)
    s3d.material(seat, *CHECKER_BLUE)

    # Four 12-gon derby wheels (d = 380 mm, outer X in [-590, +590] = 1180 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-740, 780):
        for wx, hx in ((-586, -590), (586 - 72, 590 - 80)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 380), 72),
                       ry=90, x=wx, y=wy, z=190)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 184), 80),
                       ry=90, x=hx, y=wy, z=190)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *ROCKET_RED)

    # Live flight-yoke steering wheel (steer_spin, 3.2 kg, revolute Z, 0..90 deg)
    yoke_bar = s3d.at(s3d.box("yoke_cross", 340, 44, 36), x=0, y=-220, z=590)
    horn_l = s3d.at(s3d.box("yoke_horn_l", 44, 140, 90), x=-150, y=-220, z=590)
    horn_r = s3d.at(s3d.box("yoke_horn_r", 44, 140, 90), x=150, y=-220, z=590)
    steer = s3d.join(yoke_bar, horn_l, horn_r)
    s3d.material(steer, *CHECKER_BLUE)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_cardboard_rocket_1p", body, red_parts, duct, seat, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_cardboard_rocket_1p.glb")
