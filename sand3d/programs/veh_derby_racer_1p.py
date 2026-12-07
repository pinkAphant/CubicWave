"""veh_derby_racer_1p — 1100 x 2200 x 950 1-Person Adult IRL-Size Doorless Hop-In Pine Derby Racer.

Inspired by The Little Rascals (1994) "The Blur": heavy chamfered pine plank chassis slab
(y in [-1100, +1100]), tapered aerodynamic crate-wood nose cowling with galvanized washboard
grille and #7 badge on the hood, open doorless hop-in sides (low side rails), single wooden
crate bucket seat with crimson cushion (z = 260), rear vertical stovepipe/periscope exhaust
stack reaching exact z = 950 mm, four 12-gon spoked derby wheels (d = 380 mm, spanning outer
width X in [-550, +550] = 1100 mm, touching floor z = 0), and an angled steering column with
a live revolute steering wheel (steer_spin, kind="revolute", axis="Z", range=(0, 90)).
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

W, L, H = 1100, 2200, 950
PINE = ("pine", "#c88a48")
CRATE = ("oak", "#a66c32")
GALV = ("brushed_steel", "#a4adb6")
CRIMSON = ("fabric", "#c82828")
TIRE = ("rubber", "#1d2228")
SPOKE = ("painted_metal", "#d43828")
BADGE = ("painted_metal", "#f2c428")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 85.0, "steer_spin": 3.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_racer_1p",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.28, -0.25]},
            {"role": "foot_l", "pos": [-0.16, 0.20, 0.45]},
            {"role": "foot_r", "pos": [0.16, 0.20, 0.45]},
            {"role": "hand_l", "pos": [-0.17, 0.62, 0.18]},
            {"role": "hand_r", "pos": [0.17, 0.62, 0.18]},
        ],
    },
}


def build():
    # Heavy chamfered pine plank chassis slab (y in [-1100, +1100], length 2200 mm)
    plank = s3d.chamfer(s3d.at(s3d.box("body", 760, L, 64), z=156), 16)
    # Tapered crate-wood nose cowling (y in [-1060, -280])
    cowl_low = s3d.at(s3d.box("cowl_low", 680, 780, 220), y=-670, z=220)
    cowl_top = s3d.chamfer(s3d.at(s3d.box("cowl_top", 560, 740, 140), y=-650, z=440), 28)
    # Low hop-in side rails (open doorless cockpit between y=-280 and y=+450)
    rail_l = s3d.at(s3d.box("rail_l", 44, 1400, 96), x=-358, y=-50, z=220)
    rail_r = s3d.at(s3d.box("rail_r", 44, 1400, 96), x=358, y=-50, z=220)
    # Rear engine crate & wooden bucket seat frame
    seat_base = s3d.at(s3d.box("seat_base", 540, 480, 40), y=250, z=220)
    seat_back = s3d.at(s3d.box("seat_back", 540, 60, 420), y=490, z=220)
    rear_crate = s3d.chamfer(s3d.at(s3d.box("rear_crate", 640, 520, 340), y=780, z=220), 14)
    # Angled steering column mast reaching z = 600 at y = -180
    steer_col = s3d.at(s3d.box("steer_col", 70, 70, 260), y=-180, z=340)
    body = s3d.join(plank, cowl_low, cowl_top, rail_l, rail_r,
                    seat_base, seat_back, rear_crate, steer_col)
    s3d.material(body, *PINE)

    # Galvanized washboard grille, twin axles, and rear stovepipe/periscope stack reaching z = 950
    grille = s3d.at(s3d.box("washboard_grille", 460, 36, 260), y=-1062, z=250)
    for gz in (280, 340, 400, 460):
        grille = s3d.join(grille, s3d.at(s3d.box("slat", 420, 48, 18), y=-1066, z=gz))
    axle_f = s3d.at(s3d.box("axle_f", 980, 48, 48), y=-700, z=166)
    axle_r = s3d.at(s3d.box("axle_r", 980, 48, 48), y=700, z=166)
    pipe_v = s3d.at(s3d.box("stovepipe", 96, 96, 390), x=180, y=880, z=560)
    pipe_cap = s3d.at(s3d.box("periscope_cap", 130, 180, 80), x=180, y=840, z=H - 80)
    galv = s3d.join(grille, axle_f, axle_r, pipe_v, pipe_cap)
    s3d.material(galv, *GALV)

    # Crimson seat cushion at z = 260 + backrest pad
    cushion = s3d.at(s3d.box("seat_cushion", 500, 440, 56), y=240, z=260)
    back_pad = s3d.at(s3d.box("back_pad", 480, 44, 300), y=445, z=320)
    seat_trim = s3d.join(cushion, back_pad)
    s3d.material(seat_trim, *CRIMSON)

    # Number #7 badge plaque on hood
    badge_plate = s3d.at(s3d.box("hood_badge", 320, 320, 14), y=-650, z=580)
    num_top = s3d.at(s3d.box("num7_top", 180, 44, 22), y=-730, z=580)
    num_stem = s3d.at(s3d.box("num7_stem", 44, 200, 22), x=30, y=-630, z=580)
    badge = s3d.join(badge_plate, num_top, num_stem)
    s3d.material(badge, *BADGE)

    # Four 12-gon spoked derby wheels (d = 380 mm, outer X in [-550, +550] = 1100 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-700, 700):
        for wx, hx in ((-546, -550), (546 - 70, 550 - 78)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 380), 70),
                       ry=90, x=wx, y=wy, z=190)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 180), 78),
                       ry=90, x=hx, y=wy, z=190)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *SPOKE)

    # Live revolute steering wheel (steer_spin, kind="revolute", axis="Z", range=(0, 90))
    rim = s3d.at(s3d.extrude("steer_wheel", s3d.polygon(12, 340), 36),
                 x=0, y=-180, z=600)
    hole = s3d.at(s3d.extrude("steer_hole", s3d.polygon(12, 240), 60),
                  x=0, y=-180, z=588)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 280, 32, 28), y=-180, z=604)
    spoke_y = s3d.at(s3d.box("spoke_y", 32, 280, 28), y=-180, z=604)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *SPOKE)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_racer_1p", body, galv, seat_trim, badge, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_racer_1p.glb")
