"""prop_arcade_cabinet — Moonstreet 2AM arcade cabinet, spec §4 (720 x 880 x 1920, 95 kg).

One joined chassis "body" (cabinet shell + sloped control deck, dark painted metal)
with recessed angled CRT bay and marquee slot cut clean through the front; the
glowing CRT, the backlit marquee and the chrome stick/button cluster ride as their
own material nodes. Deco soften: every edge chamfered 30 before the join.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

# --- exporter compatibility (see swarm report): sand3d.materials.look() pops
# "kind" off its result, but export_khr._density() reads look(tag)["kind"] — a
# tagged dynamic root or moving leaf crashes the exporter. Restore the key on
# look()'s return, in memory only; no repo file is touched.
if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look
    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values
    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 720, 880, 1920
Y = D / 2                                            # 440, front face at -440
DARK = ("painted_metal", "#23272b")
NEON_SCREEN = ("plastic", "#8ff7ff")
NEON_MARQUEE = ("plastic", "#ff2d95")


PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 95.0},
    "root_extras": {
        "propRole": "arcade_cabinet",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_l", "pos": [-0.15, 0.24, 0.23]},
            {"role": "hand_r", "pos": [0.15, 0.24, 0.23]},
            {"role": "foot_l", "pos": [-0.16, -0.96, 0.53]},
            {"role": "foot_r", "pos": [0.16, -0.96, 0.53]},
        ],
    },
}


def build():
    body = s3d.box("body", W, 880, H)               # z 0..1920, front at -440
    # kick recess: rails remain at the front/back/sides of the 100 base
    body = s3d.cut(body, s3d.at(s3d.box("kick_cut", 640, 800, 100), z=0))
    # CRT bay: 600 wide, 180 deep (20 through the face), z 1160..1700
    body = s3d.cut(body, s3d.at(s3d.box("crt_cut", 600, 180, 540),
                                  y=-370, z=1160))
    # marquee slot: 620 wide, 100 deep, z 1720..1880
    body = s3d.cut(body, s3d.at(s3d.box("marquee_cut", 620, 100, 160),
                                  y=-395, z=1720))
    # control-deck notch under the screen: 660 x 300, z 930..1150
    body = s3d.cut(body, s3d.at(s3d.box("deck_cut", 660, 300, 220),
                                  y=-290, z=1040))
    body = s3d.chamfer(body, 30)
    # sloped deck wedge filling the notch: 660 wide, 260 deep, rises 120 to the back
    deck = s3d.extrude("deck", s3d.poly([(0, 0), (260, 0), (260, 120)]), 660)
    deck = s3d.at(deck, rx=90, rz=90, x=-330, y=-440, z=950)
    body = s3d.join(body, deck)
    s3d.material(body, *DARK)

    # glowing CRT, tipped 8 deg so the top leans back into the bay
    screen = s3d.at(s3d.box("crt_glow", 560, 40, 520),
                    rx=-8, y=-345, z=1430, anchor="center")
    s3d.material(screen, *NEON_SCREEN, emission=1.8)

    # backlit marquee panel in its slot
    marquee = s3d.at(s3d.box("marquee_glow", 600, 30, 140), y=-410, z=1730)
    s3d.material(marquee, *NEON_MARQUEE, emission=2.0)

    # twin chrome sticks with dome balls + four buttons, sunk into the deck slope
    controls = s3d.at(s3d.cylinder("stick", 30, 120), x=-150, y=-230, z=1030)
    controls = s3d.join(controls, s3d.at(s3d.cylinder("stick", 30, 120),
                                         x=150, y=-230, z=1030))
    for sign in (-1, 1):
        controls = s3d.join(controls, s3d.at(s3d.dome("ball", 60, 30),
                                             x=sign * 150, y=-230, z=1150))
    for bx, by, bz in ((-130, -300, 1010), (-70, -320, 1000),
                       (70, -320, 1000), (130, -300, 1010)):
        controls = s3d.join(controls, s3d.at(s3d.cylinder("button", 45, 14),
                                             x=bx, y=by, z=bz))
    s3d.material(controls, "chrome")

    return s3d.assembly("prop_arcade_cabinet", body, screen, marquee, controls)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_arcade_cabinet.glb")
