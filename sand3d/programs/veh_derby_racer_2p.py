"""veh_derby_racer_2p — 1200 x 3000 x 1150 2-Person Adult Co-op Tandem Pine Derby Smash Racer.

Stretched full 3000 mm C12 module length (y in [-1500, +1500]), 1200 mm wide across four
heavy 12-gon iron-rimmed wagon/derby wheels (d = 420 mm, X in [-600, +600], touching floor z = 0),
completely doorless wide hop-in tandem cockpit with TWO adult seats (Front Driver Seat at y = -250
and Rear Co-Driver / Brakeman / Gunner Seat at y = +650), galvanized tub nose cowling with twin
headlamp cans, tall rear periscope / dual stovepipe exhaust stack reaching exact z = 1150 mm,
plus TWO live joints: front steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg) and rear
co-driver brake_lever handbrake/gadget lever (4.0 kg, revolute X, 0..45 deg).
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

W, L, H = 1200, 3000, 1150
PINE = ("pine", "#c48442")
GALV = ("brushed_steel", "#9ea8b2")
CRIMSON = ("fabric", "#c82828")
TIRE = ("rubber", "#1c2026")
RIM = ("painted_metal", "#d43828")
LAMP = ("plastic", "#ffe680")
BRASS = ("brass", "#d8a838")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 125.0, "steer_spin": 3.5, "brake_lever": 4.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_racer_2p",
        "socketType": "floor",
        "contactDots": [
            {"role": "driver_butt", "pos": [0.0, 0.30, 0.25]},
            {"role": "driver_hand_l", "pos": [-0.18, 0.66, 0.62]},
            {"role": "driver_hand_r", "pos": [0.18, 0.66, 0.62]},
            {"role": "codriver_butt", "pos": [0.0, 0.34, -0.65]},
            {"role": "codriver_hand_l", "pos": [-0.24, 0.64, -0.45]},
            {"role": "codriver_hand_r", "pos": [0.38, 0.68, -0.55]},
        ],
    },
}


def build():
    # Stretched 3000 mm chamfered pine plank chassis slab (y in [-1500, +1500])
    plank = s3d.chamfer(s3d.at(s3d.box("body", 840, L, 72), z=168), 18)
    # Front timber subframe under galvanized tub cowling
    nose_frame = s3d.at(s3d.box("nose_frame", 760, 760, 180), y=-1080, z=240)
    # Low hop-in side Rub-Rails leaving wide doorless tandem cockpit open
    rail_l = s3d.at(s3d.box("rail_l", 48, 2200, 96), x=-396, y=-50, z=240)
    rail_r = s3d.at(s3d.box("rail_r", 48, 2200, 96), x=396, y=-50, z=240)
    # Front Driver Seat frame (y = -250) + Rear Co-Driver Seat frame (y = +650)
    seat1_base = s3d.at(s3d.box("seat1_base", 580, 440, 44), y=-250, z=240)
    seat1_back = s3d.at(s3d.box("seat1_back", 580, 56, 400), y=-20, z=240)
    seat2_base = s3d.at(s3d.box("seat2_base", 600, 460, 80), y=650, z=240)
    seat2_back = s3d.at(s3d.box("seat2_back", 600, 60, 440), y=890, z=240)
    # Rear boiler/engine crate + steering column mast
    rear_crate = s3d.chamfer(s3d.at(s3d.box("rear_crate", 740, 520, 380), y=1200, z=240), 16)
    steer_col = s3d.at(s3d.box("steer_col", 76, 76, 400), y=-620, z=240)
    body = s3d.join(plank, nose_frame, rail_l, rail_r,
                    seat1_base, seat1_back, seat2_base, seat2_back,
                    rear_crate, steer_col)
    s3d.material(body, *PINE)

    # Galvanized wash-tub nose cowling, axles, and tall rear periscope + dual stovepipe exhaust (z = 1150)
    tub_cowl = s3d.chamfer(s3d.at(s3d.box("galv_tub_cowl", 720, 740, 320), y=-1070, z=300), 36)
    grille = s3d.at(s3d.box("tub_grille", 500, 36, 220), y=-1445, z=330)
    axle_f = s3d.at(s3d.box("axle_f", 1060, 54, 54), y=-1020, z=183)
    axle_r = s3d.at(s3d.box("axle_r", 1060, 54, 54), y=1020, z=183)
    stack_l = s3d.at(s3d.box("stovepipe_l", 92, 92, 500), x=-220, y=1260, z=620)
    stack_r = s3d.at(s3d.box("stovepipe_r", 92, 92, 500), x=220, y=1260, z=620)
    periscope = s3d.at(s3d.box("periscope_mast", 110, 110, 530), x=0, y=1260, z=620)
    peri_head = s3d.at(s3d.box("periscope_head", 180, 220, 110), x=0, y=1210, z=H - 110)
    galv = s3d.join(tub_cowl, grille, axle_f, axle_r, stack_l, stack_r, periscope, peri_head)
    s3d.material(galv, *GALV)

    # Twin soup-can headlamps on the front galvanized cowling
    can_l = s3d.at(s3d.extrude("headlamp_l", s3d.polygon(12, 140), 110),
                   rx=90, x=-270, y=-1390, z=470)
    can_r = s3d.at(s3d.extrude("headlamp_r", s3d.polygon(12, 140), 110),
                   rx=90, x=270, y=-1390, z=470)
    lamps = s3d.join(can_l, can_r)
    s3d.material(lamps, *LAMP, emission=1.5)

    # Twin crimson seat cushions (front driver at y=-250, rear co-driver at y=+650)
    cush1 = s3d.at(s3d.box("driver_cushion", 540, 400, 56), y=-255, z=284)
    back1 = s3d.at(s3d.box("driver_backpad", 520, 40, 260), y=-55, z=340)
    cush2 = s3d.at(s3d.box("codriver_cushion", 560, 420, 56), y=645, z=320)
    back2 = s3d.at(s3d.box("codriver_backpad", 540, 40, 280), y=855, z=380)
    cushions = s3d.join(cush1, back1, cush2, back2)
    s3d.material(cushions, *CRIMSON)

    # Four 12-gon iron-rimmed wagon/derby wheels (d = 420 mm, X in [-600, +600] = 1200 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-1020, 1020):
        for wx, hx in ((-596, -600), (596 - 80, 600 - 88)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 420), 80),
                       ry=90, x=wx, y=wy, z=210)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 200), 88),
                       ry=90, x=hx, y=wy, z=210)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *RIM)

    # Joint 1: Front steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("steer_wheel", s3d.polygon(12, 360), 38),
                 x=0, y=-620, z=640)
    hole = s3d.at(s3d.extrude("steer_hole", s3d.polygon(12, 250), 60),
                  x=0, y=-620, z=628)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 300, 34, 30), y=-620, z=644)
    spoke_y = s3d.at(s3d.box("spoke_y", 34, 300, 30), y=-620, z=644)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *RIM)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    # Joint 2: Rear co-driver brake_lever handbrake/gadget lever (4.0 kg, revolute X, 0..45 deg)
    lever_arm = s3d.at(s3d.box("brake_arm", 36, 44, 420), x=380, y=550, z=280)
    lever_grip = s3d.at(s3d.box("brake_grip", 64, 80, 64), x=380, y=550, z=660)
    lever = s3d.join(lever_arm, lever_grip)
    s3d.material(lever, *BRASS)
    s3d.joint("brake_lever", lever, on=s3d.bbox(body, "+X"),
              kind="revolute", axis="X", range=(0, 45))

    return s3d.assembly("veh_derby_racer_2p", body, galv, lamps, cushions, wheels, hubs, steer, lever)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_racer_2p.glb")
