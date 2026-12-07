"""veh_derby_crate_rod_1p — 1100 x 2400 x 1050 "The Orange Crate Special" Apple-Crate & Barrel-Nose Racer.

Variation 4: Half-cut ribbed steel drum nose cone (#d85a2a hazard orange + chrome bands), open
doorless slatted wooden shipping-crate cockpit (#c49a52) on a 2400 mm pine frame (Y in [-1200, +1200]),
oversized rear fin / wooden spoiler wing reaching exact z = 1050 mm, 4 wide 12-gon derby wheels
(d = 380 mm, outer X = 1100 mm, touching floor z = 0), driver IK contactDots, and live steer_spin
steering wheel (3.5 kg, revolute Z, 0..90 deg).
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

W, L, H = 1100, 2400, 1050
CRATE = ("pine", "#c49a52")
OAK = ("oak", "#8c5c2c")
ORANGE = ("painted_metal", "#d85a2a")
CHROME = ("chrome", "#d8dfe6")
TIRE = ("rubber", "#1d2228")
DARK = ("fabric", "#2b2e33")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 98.0, "steer_spin": 3.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_crate_rod_1p",
        "socketType": "floor",
        "contactDots": [
            {"role": "butt", "pos": [0.0, 0.28, -0.26]},
            {"role": "foot_l", "pos": [-0.16, 0.20, 0.46]},
            {"role": "foot_r", "pos": [0.16, 0.20, 0.46]},
            {"role": "hand_l", "pos": [-0.17, 0.62, 0.20]},
            {"role": "hand_r", "pos": [0.17, 0.62, 0.20]},
        ],
    },
}


def build():
    # 2400 mm pine ladder frame (Y in [-1200, +1200]) + open doorless slatted apple-crate cockpit
    plank = s3d.chamfer(s3d.at(s3d.box("body", 740, L, 64), x=0, y=0, z=156), 14)
    # Slatted shipping-crate rear tub & low hop-in side slats
    slat_l1 = s3d.at(s3d.box("slat_l1", 40, 1320, 70), x=-350, y=100, z=220)
    slat_l2 = s3d.at(s3d.box("slat_l2", 40, 680, 70), x=-350, y=520, z=320)
    slat_r1 = s3d.at(s3d.box("slat_r1", 40, 1320, 70), x=350, y=100, z=220)
    slat_r2 = s3d.at(s3d.box("slat_r2", 40, 680, 70), x=350, y=520, z=320)
    rear_box = s3d.at(s3d.box("apple_crate_rear", 700, 560, 380), x=0, y=880, z=220)
    seat_base = s3d.at(s3d.box("seat_base", 540, 440, 44), x=0, y=260, z=220)
    seat_back = s3d.at(s3d.box("seat_back", 540, 56, 420), x=0, y=490, z=220)
    steer_col = s3d.at(s3d.box("steer_col", 72, 72, 380), x=0, y=-200, z=220)
    # Oversized rear wooden spoiler uprights & dual-element wing reaching exact z = 1050 mm
    fin_l = s3d.at(s3d.box("spoiler_fin_l", 44, 340, 450), x=-280, y=960, z=600)
    fin_r = s3d.at(s3d.box("spoiler_fin_r", 44, 340, 450), x=280, y=960, z=600)
    wing = s3d.chamfer(s3d.at(s3d.box("spoiler_wing", 880, 320, 64), x=0, y=980, z=H - 64), 12)
    body = s3d.join(plank, slat_l1, slat_l2, slat_r1, slat_r2,
                    rear_box, seat_base, seat_back, steer_col, fin_l, fin_r, wing)
    s3d.material(body, *CRATE)

    # Half-cut ribbed steel drum nose cone (#d85a2a hazard orange)
    drum_base = s3d.at(s3d.box("drum_cradle", 640, 860, 180), x=0, y=-720, z=220)
    drum_top = s3d.chamfer(s3d.at(s3d.box("drum_hood", 620, 860, 220), x=0, y=-720, z=400), 64)
    spoiler_plates = s3d.join(
        s3d.at(s3d.box("endplate_l", 28, 380, 220), x=-440, y=980, z=H - 220),
        s3d.at(s3d.box("endplate_r", 28, 380, 220), x=440, y=980, z=H - 220),
    )
    orange_parts = s3d.join(drum_base, drum_top, spoiler_plates)
    s3d.material(orange_parts, *ORANGE)

    # Chrome barrel ribs, front grille mesh, headers, and twin axles
    rib1 = s3d.at(s3d.box("drum_rib_1", 652, 48, 360), x=0, y=-1100, z=240)
    rib2 = s3d.at(s3d.box("drum_rib_2", 652, 48, 380), x=0, y=-720, z=240)
    rib3 = s3d.at(s3d.box("drum_rib_3", 652, 48, 380), x=0, y=-340, z=240)
    axle_f = s3d.at(s3d.box("axle_f", 980, 50, 50), x=0, y=-800, z=165)
    axle_r = s3d.at(s3d.box("axle_r", 980, 50, 50), x=0, y=800, z=165)
    hdr_l = s3d.at(s3d.box("header_l", 70, 560, 64), x=-370, y=-540, z=290)
    hdr_r = s3d.at(s3d.box("header_r", 70, 560, 64), x=370, y=-540, z=290)
    chrome = s3d.join(rib1, rib2, rib3, axle_f, axle_r, hdr_l, hdr_r)
    s3d.material(chrome, *CHROME)

    # Dark canvas driver seat cushion
    cushion = s3d.join(
        s3d.at(s3d.box("seat_cushion", 500, 400, 56), x=0, y=250, z=264),
        s3d.at(s3d.box("seat_backpad", 480, 44, 280), x=0, y=450, z=320),
    )
    s3d.material(cushion, *DARK)

    # Four wide 12-gon derby wheels (d = 380 mm, outer X in [-550, +550] = 1100 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-800, 800):
        for wx, hx in ((-546, -550), (546 - 76, 550 - 84)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 380), 76),
                       ry=90, x=wx, y=wy, z=190)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 184), 84),
                       ry=90, x=hx, y=wy, z=190)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *ORANGE)

    # Live steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("steer_wheel", s3d.polygon(12, 340), 36),
                 x=0, y=-200, z=600)
    hole = s3d.at(s3d.extrude("steer_hole", s3d.polygon(12, 240), 60),
                  x=0, y=-200, z=588)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 280, 32, 28), x=0, y=-200, z=604)
    spoke_y = s3d.at(s3d.box("spoke_y", 32, 280, 28), x=0, y=-200, z=604)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *OAK)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("veh_derby_crate_rod_1p", body, orange_parts, chrome, cushion, wheels, hubs, steer)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_crate_rod_1p.glb")
