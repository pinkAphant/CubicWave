"""veh_derby_bathtub_1p — 1150 x 2300 x 980 "The Suds Scrambler" Cast-Iron Clawfoot Bathtub Derby Racer.

Variation 3: A hollowed porcelain-white & pastel-teal cast-iron bathtub (s3d.cut open doorless
hop-in tub cockpit!) bolted onto pine 2x6 chassis runners (Y in [-1150, +1150] = 2300 mm) with
4 gold/crimson 12-gon spoked derby wheels (d = 380 mm, outer X width 1150 mm, touching floor z = 0),
brass shower-pipe rollbar/exhaust reaching exact z = 980 mm, wooden bath-stool driver seat
(contactDots), and a brass valve-wheel steering wheel (steer_spin, 3.5 kg, revolute Z, 0..90 deg).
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

W, L, H = 1150, 2300, 980
PINE = ("pine", "#c88a48")
TEAL = ("painted_metal", "#4ca6a8")
PORCELAIN = ("ceramic", "#f5f4ee")
BRASS = ("brass", "#d9a938")
CRIMSON = ("painted_metal", "#c82828")
TIRE = ("rubber", "#1d2228")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 92.0, "steer_spin": 3.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_bathtub_1p",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.30, -0.28]},
            {"role": "foot_l", "pos": [-0.16, 0.22, 0.42]},
            {"role": "foot_r", "pos": [0.16, 0.22, 0.42]},
            {"role": "hand_l", "pos": [-0.16, 0.64, 0.22]},
            {"role": "hand_r", "pos": [0.16, 0.64, 0.22]},
        ],
    },
}


def build():
    # Pine 2x6 chassis runners spanning Y in [-1150, +1150] = 2300 mm + wooden bath-stool driver seat
    runner_l = s3d.chamfer(s3d.at(s3d.box("body", 140, L, 68), x=-260, y=0, z=156), 14)
    runner_r = s3d.chamfer(s3d.at(s3d.box("runner_r", 140, L, 68), x=260, y=0, z=156), 14)
    cross_f = s3d.at(s3d.box("cross_f", 760, 180, 56), x=0, y=-880, z=162)
    cross_m = s3d.at(s3d.box("cross_m", 760, 220, 56), x=0, y=0, z=162)
    cross_r = s3d.at(s3d.box("cross_r", 760, 180, 56), x=0, y=880, z=162)
    stool_seat = s3d.at(s3d.box("bath_stool", 480, 420, 56), x=0, y=280, z=250)
    stool_back = s3d.at(s3d.box("bath_back", 460, 54, 340), x=0, y=490, z=250)
    steer_post = s3d.at(s3d.box("steer_post", 72, 72, 370), x=0, y=-220, z=250)
    body = s3d.join(runner_l, runner_r, cross_f, cross_m, cross_r, stool_seat, stool_back, steer_post)
    s3d.material(body, *PINE)

    # Hollowed pastel-teal & porcelain-white cast-iron clawfoot bathtub shell (s3d.cut open hop-in cockpit!)
    tub_outer = s3d.chamfer(s3d.at(s3d.box("tub_shell", 780, 1880, 380), x=0, y=-40, z=224), 48)
    tub_cavity = s3d.at(s3d.box("tub_cavity", 620, 1420, 360), x=0, y=-20, z=264)
    # Side hop-in notches cut low on both sides so it reads as an easy hop-in bathtub racer
    hop_cut = s3d.at(s3d.box("hop_cut", 900, 740, 220), x=0, y=80, z=410)
    tub_outer = s3d.cut(tub_outer, tub_cavity, hop_cut)
    s3d.material(tub_outer, *TEAL)

    # Porcelain rolled rim lip & front soap-dish hood badge
    rim_outer = s3d.chamfer(s3d.at(s3d.box("porcelain_rim", 820, 1920, 54), x=0, y=-40, z=570), 18)
    rim_hole = s3d.at(s3d.box("rim_hole", 600, 1460, 90), x=0, y=-20, z=550)
    rim_hop = s3d.at(s3d.box("rim_hop", 920, 760, 90), x=0, y=80, z=550)
    porcelain = s3d.cut(rim_outer, rim_hole, rim_hop)
    soap_nose = s3d.chamfer(s3d.at(s3d.box("soap_nose", 460, 280, 120), x=0, y=-1000, z=440), 24)
    porcelain = s3d.join(porcelain, soap_nose)
    s3d.material(porcelain, *PORCELAIN)

    # Cast-iron clawfeet, axles, and brass shower-pipe rollbar/exhaust reaching exact z = 980 mm
    axle_f = s3d.at(s3d.box("axle_f", 1020, 50, 50), x=0, y=-740, z=165)
    axle_r = s3d.at(s3d.box("axle_r", 1020, 50, 50), x=0, y=740, z=165)
    pipe_l = s3d.at(s3d.box("shower_pipe_l", 64, 64, 420), x=-260, y=740, z=560)
    pipe_r = s3d.at(s3d.box("shower_pipe_r", 64, 64, 420), x=260, y=740, z=560)
    pipe_top = s3d.at(s3d.box("shower_arch", 584, 64, 64), x=0, y=740, z=H - 64)
    shower_head = s3d.at(s3d.box("shower_bell", 160, 180, 90), x=0, y=640, z=H - 110)
    faucet = s3d.at(s3d.box("front_faucet", 240, 120, 110), x=0, y=-880, z=570)
    brass = s3d.join(axle_f, axle_r, pipe_l, pipe_r, pipe_top, shower_head, faucet)
    for cy in (-680, 640):
        for cx in (-370, 370):
            claw = s3d.at(s3d.box("clawfoot", 84, 110, 110), x=cx, y=cy, z=160)
            brass = s3d.join(brass, claw)
    s3d.material(brass, *BRASS)

    # Four 12-gon spoked derby wheels (d = 380 mm, outer X in [-575, +575] = 1150 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-740, 740):
        for wx, hx in ((-571, -575), (571 - 72, 575 - 80)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 380), 72),
                       ry=90, x=wx, y=wy, z=190)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 184), 80),
                       ry=90, x=hx, y=wy, z=190)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *CRIMSON)

    # Brass valve-wheel steering wheel (steer_spin, 3.5 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("valve_wheel", s3d.polygon(12, 330), 36),
                 x=0, y=-220, z=620)
    hole = s3d.at(s3d.extrude("valve_hole", s3d.polygon(12, 230), 60),
                  x=0, y=-220, z=608)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 270, 32, 28), x=0, y=-220, z=624)
    spoke_y = s3d.at(s3d.box("spoke_y", 32, 270, 28), x=0, y=-220, z=624)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *BRASS)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_bathtub_1p", body, tub_outer, porcelain, brass, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_bathtub_1p.glb")
