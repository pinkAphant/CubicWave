"""litter_takeout_noodle_carton — pagoda-style white takeout noodle pail with wire bail handle and chopsticks (128x128x152 mm).

Tapered trapezoidal `ceramic` (#F0EBDD) box lofted from 86x86 base to 118x118 top (z=0..112)
with a hollow interior well, 4 splayed folded top flaps (tips spanning the full 128 mm plan),
a red `painted_metal` (#B3322B) side accent band, an arched `steel` (#8A9096) wire bail handle
topping out at z=152, and twin `birch` (#D8BC8A) chopsticks rising from the open well.
Dynamic physics prop, 0.3 kg.
"""
import sand3d as s3d

BASE_W, TOP_W, BODY_H = 86, 118, 112

WHITE = ("ceramic", "#F0EBDD")
RED = ("painted_metal", "#B3322B")
STEEL = ("steel", "#8A9096")
BIRCH = ("birch", "#D8BC8A")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "noodle_carton_body",
    "mass_kg": {"noodle_carton_body": 0.3},
    "root_extras": {"propRole": "litter_takeout_noodle_carton", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    outer = s3d.loft("noodle_carton_body",
                     s3d.at(s3d.rect(BASE_W, BASE_W), z=0),
                     s3d.at(s3d.rect(TOP_W, TOP_W), z=BODY_H))
    cavity = s3d.loft("noodle_carton_well",
                      s3d.at(s3d.rect(58, 58), z=BODY_H - 46),
                      s3d.at(s3d.rect(94, 94), z=BODY_H + 20))
    body = s3d.material(s3d.cut(outer, cavity), *WHITE)

    # red accent band around the mid-body (body width at z=46..60 is ~99)
    band = s3d.material(s3d.at(s3d.box("noodle_carton_band", 104, 104, 14), z=46), *RED)

    # 4 splayed folded top flaps, tips reaching the 128 mm plan envelope
    flaps = []
    for name, dims, x, y, rx, ry in (
            ("flap_front", (96, 12, 34), 0, -44, 25, 0), ("flap_back", (96, 12, 34), 0, 44, -25, 0),
            ("flap_left", (12, 96, 34), -44, 0, 0, -25), ("flap_right", (12, 96, 34), 44, 0, 0, 25)):
        f = s3d.at(s3d.box(f"noodle_carton_{name}", *dims), x=x, y=y, z=104, rx=rx, ry=ry)
        flaps.append(s3d.material(f, *WHITE))

    with s3d.facets(6):
        handle = s3d.material(
            s3d.wire("noodle_carton_bail_handle",
                     [(-56, 0, BODY_H - 8), (-40, 0, 140), (0, 0, 147), (40, 0, 140), (56, 0, BODY_H - 8)], 10),
            *STEEL)
        stick_a = s3d.material(
            s3d.at(s3d.cylinder("chopstick_a", 10, 100), x=14, y=10, rx=14, ry=-12, z=40), *BIRCH)
        stick_b = s3d.material(
            s3d.at(s3d.cylinder("chopstick_b", 10, 96), x=26, y=-6, rx=10, ry=-18, z=40), *BIRCH)

    return s3d.assembly("litter_takeout_noodle_carton", body, band, *flaps, handle, stick_a, stick_b)
