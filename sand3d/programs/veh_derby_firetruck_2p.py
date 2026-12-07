"""veh_derby_firetruck_2p — 1250 x 3000 x 1250 "Hook & Ladder #9" 2-Person Co-op Fire-Engine Derby Wagon.

Variation 5: Full 3000 mm fire-engine-red (#b81d24) and gold (#f2b705) doorless hop-in wooden
ladder wagon on 4 heavy 12-gon wheels (d = 420 mm, X = 1250 mm, touching floor z = 0), front
Driver bench + rear Co-Driver stand/seat with wooden side ladders, coiled garden-hose reel,
tall rear brass fire-bell frame reaching exact z = 1250 mm, front steer_spin steering wheel
(3.5 kg, revolute Z, 0..90 deg), and a swinging brass fire bell (bell_clapper, 2.5 kg,
revolute X, 0..45 deg).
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

W, L, H = 1250, 3000, 1250
FIRE_RED = ("painted_metal", "#b81d24")
GOLD = ("painted_metal", "#f2b705")
PINE = ("pine", "#c88a48")
BRASS = ("brass", "#d9a938")
TIRE = ("rubber", "#1c2026")
HOSE = ("rubber", "#3a6e4c")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 138.0, "steer_spin": 3.5, "bell_clapper": 2.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_firetruck_2p",
        "socketType": "floor",
        "contactDots": [
            {"role": "driver_butt", "pos": [0.0, 0.30, 0.26]},
            {"role": "driver_hand_l", "pos": [-0.18, 0.66, 0.64]},
            {"role": "driver_hand_r", "pos": [0.18, 0.66, 0.64]},
            {"role": "codriver_butt", "pos": [0.0, 0.34, -0.62]},
            {"role": "codriver_hand_l", "pos": [-0.24, 0.68, -0.45]},
            {"role": "codriver_hand_r", "pos": [0.24, 0.88, -0.42]},
        ],
    },
}


def build():
    # Stretched 3000 mm fire-engine-red wooden wagon chassis (Y in [-1500, +1500])
    plank = s3d.at(s3d.box("body", 860, L, 72), x=0, y=0, z=168)
    hood = s3d.at(s3d.box("fire_hood", 740, 740, 320), x=0, y=-1080, z=240)
    # Front Driver bench (y = -260) + Rear Co-Driver seat/stand (y = +620)
    seat1_base = s3d.at(s3d.box("seat1_base", 620, 440, 60), x=0, y=-260, z=240)
    seat1_back = s3d.at(s3d.box("seat1_back", 620, 56, 380), x=0, y=-30, z=240)
    seat2_base = s3d.at(s3d.box("seat2_base", 620, 460, 80), x=0, y=620, z=240)
    seat2_back = s3d.at(s3d.box("seat2_back", 620, 56, 420), x=0, y=860, z=240)
    boiler_box = s3d.at(s3d.box("pump_box", 760, 480, 380), x=0, y=1200, z=240)
    steer_col = s3d.at(s3d.box("steer_col", 76, 76, 400), x=0, y=-640, z=240)
    # Tall belfry arch posts behind the front seat reaching exact z = 1250 mm
    bell_post_l = s3d.at(s3d.box("bell_post_l", 64, 64, 1010), x=-240, y=280, z=240)
    bell_post_r = s3d.at(s3d.box("bell_post_r", 64, 64, 1010), x=240, y=280, z=240)
    bell_beam = s3d.at(s3d.box("bell_crossbar", 544, 72, 72), x=0, y=280, z=H - 72)
    body = s3d.join(plank, hood, seat1_base, seat1_back, seat2_base, seat2_back,
                    boiler_box, steer_col, bell_post_l, bell_post_r, bell_beam)
    s3d.material(body, *FIRE_RED)

    # Wooden side ladders mounted on external brackets (leaving hop-in footwells clear)
    ladders = None
    for sx in (-440, 440):
        r_top = s3d.at(s3d.box("ladder_rail_t", 36, 1700, 40), x=sx, y=350, z=520)
        r_bot = s3d.at(s3d.box("ladder_rail_b", 36, 1700, 40), x=sx, y=350, z=360)
        part = s3d.join(r_top, r_bot)
        for ry in (-300, 150, 600, 1050):
            rung = s3d.at(s3d.box("ladder_rung", 32, 36, 120), x=sx, y=ry, z=400)
            part = s3d.join(part, rung)
        ladders = part if ladders is None else s3d.join(ladders, part)
    s3d.material(ladders, *PINE)

    # Gold #9 bumper badge, axles, brass radiator grille & coiled garden-hose reel on rear deck
    grille = s3d.at(s3d.box("brass_grille", 520, 40, 240), x=0, y=-1455, z=280)
    bumper = s3d.at(s3d.box("front_bumper", 920, 60, 80), x=0, y=-1470, z=180)
    axle_f = s3d.at(s3d.box("axle_f", 1100, 54, 54), x=0, y=-1020, z=183)
    axle_r = s3d.at(s3d.box("axle_r", 1100, 54, 54), x=0, y=1020, z=183)
    stack = s3d.at(s3d.box("brass_stack", 110, 110, 460), x=0, y=1240, z=620)
    brass_trim = s3d.join(grille, bumper, axle_f, axle_r, stack)
    s3d.material(brass_trim, *GOLD)

    # Coiled garden-hose reel mounted on the rear pump box
    hose_drum = s3d.at(s3d.extrude("hose_reel", s3d.polygon(12, 320), 340),
                       ry=90, x=-170, y=1180, z=740)
    s3d.material(hose_drum, *HOSE)

    # Four heavy 12-gon wheels (d = 420 mm, outer X in [-625, +625] = 1250 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-1020, 1020):
        for wx, hx in ((-621, -625), (621 - 80, 625 - 88)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 420), 80),
                       ry=90, x=wx, y=wy, z=210)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 200), 88),
                       ry=90, x=hx, y=wy, z=210)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *GOLD)

    # Joint 1: Front steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("steer_wheel", s3d.polygon(12, 360), 38),
                 x=0, y=-640, z=640)
    hole = s3d.at(s3d.extrude("steer_hole", s3d.polygon(12, 250), 60),
                  x=0, y=-640, z=628)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 300, 34, 30), x=0, y=-640, z=644)
    spoke_y = s3d.at(s3d.box("spoke_y", 34, 300, 30), x=0, y=-640, z=644)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *GOLD)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    # Joint 2: Swinging brass fire bell (bell_clapper, 2.5 kg, revolute X, 0..45 deg)
    bell_yoke = s3d.at(s3d.box("bell_yoke", 80, 80, 120), x=0, y=280, z=1060)
    bell_cup = s3d.at(s3d.box("brass_bell", 220, 220, 200), x=0, y=280, z=880)
    bell = s3d.join(bell_yoke, bell_cup)
    s3d.material(bell, *BRASS)
    s3d.joint("bell_clapper", bell, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="X", range=(0, 45))

    return s3d.assembly("veh_derby_firetruck_2p", body, ladders, brass_trim, hose_drum, wheels, hubs, steer, bell)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_firetruck_2p.glb")
