"""veh_derby_shopping_trolley_2p — 1220 x 2800 x 1200 "The Checkout Blitz" Twin-Cart & Cooler Party Wagon.

Variation 9 (2-Person Loot-Hauler Class): Stretched 2800 mm backyard party soapbox built from a
chromed supermarket trolley wire cage welded to a pallet plank base, a blue ice-chest cooler
acting as the front driver's bench seat, an open rear standing/sitting loot basket for the
co-driver/gunner, a beach-umbrella mast / checkout lane #12 pole reaching exact z = 1200 mm,
4 heavy 12-gon derby wheels (d = 400 mm, outer X in [-610, +610] = 1220 mm, floor z = 0),
front steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg), and a hinged rear tailgate
loot-dump door (tailgate_drop, 3.5 kg, revolute X, 0..60 deg).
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

W, L, H = 1220, 2800, 1200
PINE = ("pine", "#c88a48")
CHROME = ("chrome", "#d8dfe6")
COOLER_BLUE = ("plastic", "#2474c8")
CART_RED = ("painted_metal", "#d82c24")
TIRE = ("rubber", "#1c2026")
SIGN_YELLOW = ("painted_metal", "#f2c428")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 118.0, "steer_spin": 3.5, "tailgate_drop": 3.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "derby_shopping_trolley_2p",
        "socketType": "floor",
        "contactDots": [
            {"role": "driver_butt", "pos": [0.0, 0.34, 0.22]},
            {"role": "driver_hand_l", "pos": [-0.18, 0.66, 0.58]},
            {"role": "driver_hand_r", "pos": [0.18, 0.66, 0.58]},
            {"role": "codriver_butt", "pos": [0.0, 0.32, -0.58]},
            {"role": "codriver_hand_l", "pos": [-0.26, 0.68, -0.35]},
            {"role": "codriver_hand_r", "pos": [0.26, 0.68, -0.35]},
        ],
    },
}


def build():
    # 2800 mm pallet plank bed (Y in [-1400, +1400]) + front steering post
    plank = s3d.chamfer(s3d.at(s3d.box("body", 840, L, 68), x=0, y=0, z=168), 16)
    slat_l = s3d.at(s3d.box("pallet_rail_l", 56, 2500, 72), x=-392, y=0, z=236)
    slat_r = s3d.at(s3d.box("pallet_rail_r", 56, 2500, 72), x=392, y=0, z=236)
    steer_col = s3d.at(s3d.box("steer_col", 76, 76, 380), x=0, y=-580, z=236)
    # Checkout lane #12 pole mast behind front seat reaching exact z = 1200 mm
    lane_mast = s3d.at(s3d.box("lane_pole", 56, 56, 964), x=-340, y=180, z=236)
    body = s3d.join(plank, slat_l, slat_r, steer_col, lane_mast)
    s3d.material(body, *PINE)

    # Chromed supermarket trolley nose basket, rear co-driver cage rails, and axles
    nose_basket = s3d.chamfer(s3d.at(s3d.box("trolley_nose", 740, 680, 320), x=0, y=-1020, z=236), 24)
    nose_cavity = s3d.at(s3d.box("nose_cavity", 640, 580, 260), x=0, y=-1020, z=310)
    nose = s3d.cut(nose_basket, nose_cavity)
    cage_l = s3d.at(s3d.box("rear_cage_l", 44, 1020, 360), x=-380, y=760, z=308)
    cage_r = s3d.at(s3d.box("rear_cage_r", 44, 1020, 360), x=380, y=760, z=308)
    axle_f = s3d.at(s3d.box("axle_f", 1080, 52, 52), x=0, y=-920, z=174)
    axle_r = s3d.at(s3d.box("axle_r", 1080, 52, 52), x=0, y=920, z=174)
    chrome = s3d.join(nose, cage_l, cage_r, axle_f, axle_r)
    s3d.material(chrome, *CHROME)

    # Blue Insulated Ice-Chest Cooler serving as the Front Driver Seat + Rear Co-Driver Cooler Seat
    cooler_1 = s3d.chamfer(s3d.at(s3d.box("driver_cooler", 580, 420, 220), x=0, y=-200, z=236), 14)
    cooler_2 = s3d.chamfer(s3d.at(s3d.box("codriver_cooler", 580, 420, 220), x=0, y=620, z=236), 14)
    coolers = s3d.join(cooler_1, cooler_2)
    s3d.material(coolers, *COOLER_BLUE)

    # White/Yellow Checkout Lane #12 lightbox sign at top of mast (z = 1200 mm) + red bumper handle
    sign_box = s3d.at(s3d.box("checkout_sign", 260, 220, 180), x=-340, y=180, z=H - 180)
    s3d.material(sign_box, *SIGN_YELLOW)

    # Four 12-gon derby wheels (d = 400 mm, outer X in [-610, +610] = 1220 mm, floor z = 0)
    wheels = None
    hubs = None
    for wy in (-920, 920):
        for wx, hx in ((-606, -610), (606 - 76, 610 - 84)):
            w = s3d.at(s3d.extrude("derby_wheel", s3d.polygon(12, 400), 76),
                       ry=90, x=wx, y=wy, z=200)
            wheels = w if wheels is None else s3d.join(wheels, w)
            h = s3d.at(s3d.extrude("wheel_hub", s3d.polygon(12, 190), 84),
                       ry=90, x=hx, y=wy, z=200)
            hubs = h if hubs is None else s3d.join(hubs, h)
    s3d.material(wheels, *TIRE)
    s3d.material(hubs, *CART_RED)

    # Joint 1: Front steer_spin steering wheel (3.5 kg, revolute Z, 0..90 deg)
    rim = s3d.at(s3d.extrude("steer_wheel", s3d.polygon(12, 350), 38),
                 x=0, y=-580, z=616)
    hole = s3d.at(s3d.extrude("steer_hole", s3d.polygon(12, 240), 60),
                  x=0, y=-580, z=604)
    rim = s3d.cut(rim, hole)
    spoke_x = s3d.at(s3d.box("spoke_x", 290, 34, 30), x=0, y=-580, z=620)
    spoke_y = s3d.at(s3d.box("spoke_y", 34, 290, 30), x=0, y=-580, z=620)
    steer = s3d.join(rim, spoke_x, spoke_y)
    s3d.material(steer, *CART_RED)
    s3d.joint("steer_spin", steer, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    # Joint 2: Rear hinged shopping-cart tailgate flap (tailgate_drop, 3.5 kg, revolute X, 0..60 deg)
    gate_frame = s3d.at(s3d.box("tailgate_frame", 716, 44, 340), x=0, y=1260, z=308)
    gate_bar = s3d.at(s3d.box("tailgate_handle", 740, 60, 56), x=0, y=1260, z=610)
    tailgate = s3d.join(gate_frame, gate_bar)
    s3d.material(tailgate, *CART_RED)
    s3d.joint("tailgate_drop", tailgate, on=s3d.bbox(body, "+Y"),
              kind="revolute", axis="X", range=(0, 60))

    return s3d.assembly("veh_derby_shopping_trolley_2p", body, chrome, coolers, sign_box, wheels, hubs, steer, tailgate)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/veh_derby_shopping_trolley_2p.glb")
