"""gadget_kite_ribbon_tail — 800 x 1400 x 1200 Tethered Diamond Kite & Streaming Ribbon Bows.

Rear bumper clamp + angled bamboo/fiberglass tow rod (body, 2.0 kg) tethered to a
vibrant diamond kite (800 mm wide) with 4 knotted bow-tie ribbons streaming behind
to Y = 1400 mm (kite_sway, 1.5 kg, revolute Z, range=(0, 45)). Click-clack impact-breakaway
derby gadget.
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

W, L, H = 800, 1400, 1200
STEEL = ("brushed_steel", "#88929c")
BAMBOO = ("pine", "#c8a25a")
KITE_RED = ("fabric", "#e62e3a")
KITE_GOLD = ("fabric", "#f5b800")
KITE_CYAN = ("fabric", "#00b4d8")
RIBBON_MAGENTA = ("fabric", "#ff2d85")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 2.0, "kite_sway": 1.5},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_kite_ribbon_tail",
        "socketType": "gadget_mount",
        "breakImpulseNs": 32.0,
    },
}


def _diamond_kite_poly():
    # Diamond kite profile in (x, z), width 800 mm (x in [-400, +400]), height 720 mm
    return [
        (0, 480),
        (400, 920),
        (0, 1200),
        (-400, 920),
    ]


def build():
    # Rear bumper click-clack clamp at Y in [0, 180], Z in [0, 90]
    clamp = s3d.chamfer(s3d.at(s3d.box("body", 160, 180, 56), y=90, z=0), 8)
    jaw = s3d.at(s3d.box("clamp_jaw", 120, 140, 44), y=90, z=56)
    # Angled bamboo/fiberglass stepped tow rod rising toward the kite bridle
    rod_low = s3d.at(s3d.box("tow_rod_low", 36, 180, 320), y=160, z=100)
    rod_high = s3d.at(s3d.box("tow_rod_high", 32, 220, 340), y=300, z=380)
    swivel = s3d.at(s3d.box("tether_swivel", 52, 60, 52), y=400, z=700)
    body = s3d.join(clamp, jaw, swivel)
    s3d.material(body, *STEEL)

    rod = s3d.join(rod_low, rod_high)
    s3d.material(rod, *BAMBOO)

    # Vibrant diamond kite (800 mm wide: X in [-400, +400], Z in [480, 1200])
    sail = s3d.at(s3d.extrude("kite_sail", s3d.poly(_diamond_kite_poly()), 24),
                  rx=90, y=540)
    s3d.material(sail, *KITE_RED)

    # Contrasting gold diamond center badge + bamboo cross-spars
    crest = s3d.material(
        s3d.at(s3d.box("kite_crest", 320, 34, 240), y=528, z=800),
        *KITE_GOLD)
    spar_h = s3d.at(s3d.box("spar_h", W, 28, 24), y=528, z=908)
    spar_v = s3d.at(s3d.box("spar_v", 24, 28, 720), y=528, z=480)
    tail_cord = s3d.at(s3d.box("tail_cord", 20, 860, 20), y=950, z=468)
    spars = s3d.material(s3d.join(spar_h, spar_v, tail_cord), *BAMBOO)

    # 4 knotted bow-tie ribbons streaming behind along +Y to exact Y = 1400 mm
    bows_a = None
    bows_b = None
    bow_specs = [
        (720, 440, True),
        (940, 400, False),
        (1160, 360, True),
        (1360, 320, False),  # y=1360 with depth 80 -> reaches exact Y = 1400 mm!
    ]
    for by, bz, is_cyan in bow_specs:
        wing_l = s3d.at(s3d.box("bow_l", 110, 80, 56), x=-65, y=by, z=bz)
        wing_r = s3d.at(s3d.box("bow_r", 110, 80, 56), x=65, y=by, z=bz)
        knot = s3d.at(s3d.box("bow_knot", 44, 52, 68), x=0, y=by, z=bz - 6)
        bpart = s3d.join(wing_l, wing_r, knot)
        if is_cyan:
            bows_a = bpart if bows_a is None else s3d.join(bows_a, bpart)
        else:
            bows_b = bpart if bows_b is None else s3d.join(bows_b, bpart)
    s3d.material(bows_a, *KITE_CYAN)
    s3d.material(bows_b, *RIBBON_MAGENTA)

    kite_assembly = s3d.group("kite_group", sail, crest, spars, bows_a, bows_b)
    s3d.joint("kite_sway", kite_assembly, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 45))

    return s3d.assembly("gadget_kite_ribbon_tail", body, rod, kite_assembly)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_kite_ribbon_tail.glb")
