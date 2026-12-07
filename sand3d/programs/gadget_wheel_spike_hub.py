"""gadget_wheel_spike_hub — 380 x 320 x 320 Chariot / Mad-Max Bolt-On Wheel-Spike Hubcap (7.0 kg).

12-gon crimson-and-dark-steel hub flange (320 x 320 mm in Y/Z) armed with a central
tapered 12-gon chrome ramming spike + 4 angled outer slasher blades projecting along X
(380 mm total X width) for popping rival derby tires on side-swipe contact!
Click-clack impact-breakaway derby gadget.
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

W, D, H = 380, 320, 320
DARK_STEEL = ("painted_metal", "#1f242b")
CRIMSON = ("painted_metal", "#b81d24")
CHROME = ("chrome", "#e2eaf2")
BRASS_LUG = ("brass", "#d4af37")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 7.0},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_wheel_spike_hub",
        "socketType": "gadget_mount",
        "breakImpulseNs": 72.0,
    },
}


def build():
    # 12-gon dark-steel wheel mounting flange (diameter 320 mm in Y/Z: Y in [-160, +160], Z in [0, 320])
    # Extruded along +X starting at x = -190 so total X span is [-190, +190] = 380 mm
    back_flange = s3d.at(s3d.extrude("body", s3d.polygon(12, D), 52),
                         ry=90, x=-190, z=160)
    hub_collar = s3d.at(s3d.extrude("hub_collar", s3d.polygon(12, 200), 48),
                        ry=90, x=-90, z=160)
    body = s3d.join(back_flange, hub_collar)
    s3d.material(body, *DARK_STEEL)

    # 12-gon crimson armored dish ring (diameter 280 mm) + 4 lug bosses
    crimson_dish = s3d.at(s3d.extrude("crimson_dish", s3d.polygon(12, 280), 48),
                          ry=90, x=-138, z=160)
    s3d.material(crimson_dish, *CRIMSON)

    # 4 brass lug nuts on the crimson dish
    lugs = None
    for ly, lz in ((-90, 160), (90, 160), (0, 70), (0, 250)):
        lug = s3d.at(s3d.box("lug_nut", 32, 28, 28), x=-95, y=ly, z=lz - 14)
        lugs = lug if lugs is None else s3d.join(lugs, lug)
    s3d.material(lugs, *BRASS_LUG)

    # Central tapered 12-gon chrome ramming spike + 4 angled outer slasher blades
    # projecting along +X to x = +190 mm (total X span [-190, +190] = 380 mm)
    spike_base = s3d.at(s3d.extrude("spike_base", s3d.polygon(12, 144), 76),
                        ry=90, x=-42, z=160)
    spike_mid = s3d.at(s3d.extrude("spike_mid", s3d.polygon(12, 100), 68),
                       ry=90, x=34, z=160)
    spike_tip = s3d.at(s3d.extrude("spike_tip", s3d.polygon(12, 56), 56),
                       ry=90, x=102, z=160)
    spike_point = s3d.at(s3d.extrude("spike_point", s3d.polygon(12, 24), 32),
                         ry=90, x=158, z=160)

    # 4 outer slasher blades projecting along X (horizontal & vertical scythes)
    blade_top = s3d.chamfer(s3d.at(s3d.box("slasher_top", 230, 28, 76), x=15, z=214), 8)
    blade_bot = s3d.chamfer(s3d.at(s3d.box("slasher_bot", 230, 28, 76), x=15, z=30), 8)
    blade_l = s3d.chamfer(s3d.at(s3d.box("slasher_l", 230, 76, 28), x=15, y=-92, z=146), 8)
    blade_r = s3d.chamfer(s3d.at(s3d.box("slasher_r", 230, 76, 28), x=15, y=92, z=146), 8)

    chrome_arsenal = s3d.material(
        s3d.join(spike_base, spike_mid, spike_tip, spike_point,
                 blade_top, blade_bot, blade_l, blade_r),
        *CHROME)

    return s3d.assembly("gadget_wheel_spike_hub",
                        body, crimson_dish, lugs, chrome_arsenal)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_wheel_spike_hub.glb")
