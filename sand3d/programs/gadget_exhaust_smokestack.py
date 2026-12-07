"""gadget_exhaust_smokestack — 320 x 440 x 1100 Tractor Coal-Roller Belching Smokestack + Hinged Rain Flapper.

Perforated chrome heat-shield muffler pipe (body, 8.0 kg) rising to z = 1040 mm,
topped by a counterweighted tin rain-flapper cap (flapper_cap, 1.0 kg, revolute X,
range=(0, 65), reaching z = 1100 mm) that clatters open under exhaust pressure!
Includes "vfxEmitter": "black_smoke" in root_extras. Click-clack impact-breakaway derby gadget.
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

W, D, H = 320, 440, 1100
CAST_IRON = ("painted_metal", "#252a30")
CHROME = ("chrome", "#d8e0e8")
TIN_CAP = ("brushed_steel", "#a4adb6")
SOOT = ("rubber", "#181a1d")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 8.0, "flapper_cap": 1.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_exhaust_smokestack",
        "socketType": "gadget_mount",
        "breakImpulseNs": 64.0,
        "vfxEmitter": "black_smoke",
    },
}


def build():
    # Click-clack cast-iron base flange + side-entry elbow manifold
    # Spanning X in [-160, +160] = 320 mm, Y in [-220, +220] = 440 mm, floor z = 0
    base_plate = s3d.chamfer(s3d.box("body", W, D, 56), 10)
    elbow = s3d.chamfer(s3d.at(s3d.box("intake_elbow", 220, 320, 140), y=-40, z=56), 16)
    hinge_ear = s3d.at(s3d.box("flapper_hinge_ear", 100, 64, 52), y=-96, z=988)
    body = s3d.join(base_plate, elbow, hinge_ear)
    s3d.material(body, *CAST_IRON)

    # Perforated chrome heat-shield muffler drum + vertical smokestack pipe rising to z = 1040 mm
    stack_pipe = s3d.at(s3d.extrude("stack_pipe", s3d.polygon(12, 160), 844), y=20, z=196)
    shield = s3d.at(s3d.extrude("heat_shield", s3d.polygon(12, 250), 540), y=20, z=240)
    # Perforation slots cut into the outer heat shield
    for sz in (300, 430, 560, 690):
        slot_x = s3d.at(s3d.box("perf_x", 280, 44, 48), y=20, z=sz)
        slot_y = s3d.at(s3d.box("perf_y", 44, 280, 48), y=20, z=sz)
        shield = s3d.cut(shield, slot_x, slot_y)
    clamp_low = s3d.at(s3d.box("shield_clamp_low", 268, 268, 28), y=20, z=220)
    clamp_hi = s3d.at(s3d.box("shield_clamp_hi", 268, 268, 28), y=20, z=772)
    chrome_stack = s3d.material(
        s3d.join(stack_pipe, shield, clamp_low, clamp_hi),
        *CHROME)

    # Soot-blackened inner exhaust bore ring at z = 1020..1040
    soot_lip = s3d.material(
        s3d.at(s3d.extrude("soot_bore", s3d.polygon(12, 136), 20), y=20, z=1020),
        *SOOT)

    # Counterweighted tin rain-flapper cap (flapper_cap, 1.0 kg, revolute X, range=(0, 65))
    # Sits on top of stack at z = 1040 mm and reaches exact z = 1100 mm
    cap_disc = s3d.at(s3d.extrude("rain_lid", s3d.polygon(12, 184), 24), y=20, z=1040)
    cap_arm = s3d.at(s3d.box("flapper_arm", 64, 280, 22), y=-20, z=1064)
    counterweight = s3d.chamfer(
        s3d.at(s3d.box("counterweight", 110, 84, 36), y=-150, z=1064), 6)
    flapper = s3d.join(cap_disc, cap_arm, counterweight)
    s3d.material(flapper, *TIN_CAP)
    s3d.joint("flapper_cap", flapper, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="X", range=(0, 65))

    return s3d.assembly("gadget_exhaust_smokestack",
                        body, chrome_stack, soot_lip, flapper)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_exhaust_smokestack.glb")
