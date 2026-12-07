"""veh_derby_radio_wagon_1p — 960 x 1800 x 880 "The Red Flyer" Classic Stamped-Steel Wagon Soapbox.

Variation 6 (Compact Lightweight Class): Classic crimson stamped-steel toy wagon bed with white
rolled lip, hollowed interior tub (s3d.cut open hop-in cockpit), black steel undercarriage trusses,
4 white-hubbed rubber wagon wheels (d = 340 mm, outer X in [-480, +480] = 960 mm, floor z = 0),
rear yellow milk-crate seat + checkered flag pennant mast reaching exact z = 880 mm, and a hinged
front T-handle pull-bar steering tiller folded back into the driver's hands (steer_spin, 3.0 kg,
revolute Z, 0..90 deg).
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

W, L, H = 960, 1800, 880
FLYER_RED = ("painted_metal", "#d42424")
CREAM_WHITE = ("painted_metal", "#f4f2eb")
CRATE_YELLOW = ("plastic", "#f0b824")
DARK_STEEL = ("painted_metal", "#262a30")
TIRE = ("rubber", "#1c2026")
PINE = ("pine", "#c88a48")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 64.0, "steer_spin": 3.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_radio_wagon_1p",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.28, -0.18]},
            {"role": "foot_l", "pos": [-0.14, 0.22, 0.38]},
            {"role": "foot_r", "pos": [0.14, 0.22, 0.38]},
            {"role": "hand_l", "pos": [-0.14, 0.56, 0.26]},
            {"role": "hand_r", "pos": [0.14, 0.56, 0.26]},
        ],
    },
}


def build():
    # Hollowed stamped-steel crimson wagon pan spanning Y in [-900, +900] = 1800 mm
    pan_outer = s3d.chamfer(s3d.at(s3d.box("body", 720, L, 240), x=0, y=0, z=210), 36)
    pan_cavity = s3d.at(s3d.box("pan_cavity", 620, 1640, 200), x=0, y=0, z=260)
    pan = s3d.cut(pan_outer, pan_cavity)
    # Front steering tiller column post inside front of wagon bed
    tiller_post = s3d.at(s3d.box("tiller_post", 64, 64, 300), x=0, y=-340, z=250)
    # Rear flag mast reaching z = 880 mm
    flag_mast = s3d.at(s3d.box("flag_mast", 36, 36, 430), x=240, y=780, z=450)
    body = s3d.join(pan, tiller_post, flag_mast)
    s3d.material(body, *FLYER_RED)

    # Cream-white rolled rim around the top of the wagon bed + rear pennant flag at z = 880
    rim_outer = s3d.chamfer(s3d.at(s3d.box("wagon_rim", 760, 1800, 36), x=0, y=0, z=434), 12)
    rim_hole = s3d.at(s3d.box("rim_hole", 616, 1636, 60), x=0, y=0, z=422)
    rim = s3d.cut(rim_outer, rim_hole)
    pennant = s3d.at(s3d.box("wagon_pennant", 24, 240, 130), x=240, y=670, z=H - 130)
    white_trim = s3d.join(rim, pennant)
    s3d.material(white_trim, *CREAM_WHITE)

    # Yellow plastic milk-crate driver seat bolted inside the rear wagon bed
    seat_crate = s3d.at(s3d.box("milk_crate_seat", 460, 420, 120), x=0, y=220, z=260)
    seat_back = s3d.at(s3d.box("milk_crate_back", 460, 56, 280), x=0, y=430, z=260)
    crate = s3d.join(seat_crate, seat_back)
    s3d.material(crate, *CRATE_YELLOW)

    # Dark steel undercarriage bolsters & axles
    bolster_f = s3d.at(s3d.box("bolster_f", 680, 110, 64), x=0, y=-580, z=150)
    bolster_r = s3d.at(s3d.box("bolster_r", 680, 110, 64), x=0, y=580, z=150)
    axle_f = s3d.at(s3d.box("axle_f", 840, 44, 44), x=0, y=-580, z=148)
    axle_r = s3d.at(s3d.box("axle_r", 840, 44, 44), x=0, y=580, z=148)
    under = s3d.join(bolster_f, bolster_r, axle_f, axle_r)
    s3d.material(under, *DARK_STEEL)

    # Four 12-gon rubber wagon wheels (d = 340 mm, outer X in [-480, +480] = 960 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-580, 580):
        for wx, hx in ((-476, -480), (476 - 64, 480 - 72)):
            w = s3d.at(s3d.extrude("wagon_wheel", s3d.polygon(12, 340), 64),
                       ry=90, x=wx, y=wy, z=170)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wagon_hub", s3d.polygon(12, 170), 72),
                       ry=90, x=hx, y=wy, z=170)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *CREAM_WHITE)

    # Live T-handle steering bar / wheel (steer_spin, 3.0 kg, revolute Z, 0..90 deg)
    t_bar = s3d.at(s3d.box("tiller_bar", 340, 44, 40), x=0, y=-340, z=550)
    t_stem = s3d.at(s3d.box("tiller_stem", 48, 220, 36), x=0, y=-340, z=552)
    grip_l = s3d.at(s3d.box("grip_l", 56, 90, 48), x=-150, y=-340, z=546)
    grip_r = s3d.at(s3d.box("grip_r", 56, 90, 48), x=150, y=-340, z=546)
    steer = s3d.join(t_bar, t_stem, grip_l, grip_r)
    s3d.material(steer, *DARK_STEEL)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_radio_wagon_1p", body, white_trim, crate, under, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_radio_wagon_1p.glb")
