"""gadget_lightbar_siren — 960 x 280 x 320 Cop / Ambulance Dual-Dome Emergency Lightbar & Chrome Siren Horn.

Brushed aluminum roof rack bar + central chrome megaphone siren (body, 5.5 kg)
flanked by glowing crimson-red (#ff1e27, emission=2.0) and police-cobalt (#0066ff,
emission=2.0) rotary beacon domes (beacon_spin, 1.2 kg, revolute Z, range=(0, 90)).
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

W, D, H = 960, 280, 320
ALUM = ("aluminium", "#b8c2cc")
CHROME = ("chrome", "#dde4ec")
DARK_POD = ("painted_metal", "#22272e")
SIREN_RED = ("plastic", "#ff1e27")
POLICE_BLUE = ("plastic", "#0066ff")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 5.5, "beacon_spin": 1.2},
    "colliderMode": "box",
    "root_extras": {
        "propRole": "gadget_lightbar_siren",
        "socketType": "gadget_mount",
        "breakImpulseNs": 48.0,
    },
}


def build():
    # Brushed aluminum roof rack bar + gutter click-clack feet
    # Spanning X in [-480, +480] = 960 mm, Y in [-140, +140] = 280 mm, floor z = 0
    foot_l = s3d.chamfer(s3d.at(s3d.box("foot_l", 90, 240, 76), x=-435, z=0), 8)
    foot_r = s3d.chamfer(s3d.at(s3d.box("foot_r", 90, 240, 76), x=435, z=0), 8)
    crossbar = s3d.chamfer(s3d.at(s3d.box("body", W, 220, 64), z=76), 12)
    center_plinth = s3d.at(s3d.box("center_plinth", 220, 240, 36), z=140)
    body = s3d.join(crossbar, foot_l, foot_r, center_plinth)
    s3d.material(body, *ALUM)

    # Dark beacon bezel rings left and right
    bezel_l = s3d.at(s3d.extrude("bezel_l", s3d.polygon(12, 236), 24), x=-310, z=140)
    bezel_r = s3d.at(s3d.extrude("bezel_r", s3d.polygon(12, 236), 24), x=310, z=140)
    bezels = s3d.material(s3d.join(bezel_l, bezel_r), *DARK_POD)

    # Central chrome megaphone siren horn spanning Y in [-140, +140] = 280 mm
    siren_driver = s3d.at(s3d.extrude("siren_driver", s3d.polygon(12, 110), 110),
                          rx=90, y=140, z=235)
    siren_cone = s3d.at(s3d.extrude("siren_cone", s3d.polygon(12, 150), 90),
                        rx=90, y=30, z=235)
    siren_bell = s3d.at(s3d.extrude("siren_bell", s3d.polygon(12, 170), 80),
                        rx=90, y=-60, z=235)
    siren = s3d.material(s3d.join(siren_driver, siren_cone, siren_bell), *CHROME)

    # Flanking glowing crimson-red (#ff1e27) and police-cobalt (#0066ff) rotary beacon domes
    # Rising from z = 164 to exact z = 320 mm (height 156 mm)
    dome_red_low = s3d.at(s3d.extrude("dome_red_low", s3d.polygon(12, 210), 110),
                          x=-310, z=164)
    dome_red_cap = s3d.at(s3d.extrude("dome_red_cap", s3d.polygon(12, 168), 46),
                          x=-310, z=274)
    dome_red = s3d.material(s3d.join(dome_red_low, dome_red_cap),
                            *SIREN_RED, emission=2.0)

    dome_blue_low = s3d.at(s3d.extrude("dome_blue_low", s3d.polygon(12, 210), 110),
                           x=310, z=164)
    dome_blue_cap = s3d.at(s3d.extrude("dome_blue_cap", s3d.polygon(12, 168), 46),
                           x=310, z=274)
    dome_blue = s3d.material(s3d.join(dome_blue_low, dome_blue_cap),
                             *POLICE_BLUE, emission=2.0)

    # Chrome rotary reflector tie-bar linking the twin beacon spinners
    spin_bar = s3d.material(
        s3d.at(s3d.box("rotor_tie", 440, 36, 28), z=200),
        *CHROME)

    beacons = s3d.group("beacon_group", dome_red, dome_blue, spin_bar)
    s3d.joint("beacon_spin", beacons, on=s3d.bbox(body, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("gadget_lightbar_siren",
                        body, bezels, siren, beacons)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gadget_lightbar_siren.glb")
