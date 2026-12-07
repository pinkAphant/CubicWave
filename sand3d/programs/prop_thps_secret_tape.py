"""prop_thps_secret_tape — 900 x 300 x 2400 THPS Secret VHS Tape Pedestal & Spinning Holo-Tape.

The iconic Tony Hawk's Pro Skater collectible: an angled hazard-striped launch
kicker pedestal supporting a high-mounted glowing cyan/gold VHS Secret Tape suspended
at z = 2400 mm on a live revolute spin joint (`tape_spin`, 0..180 deg) so it can
animate and be triggered or grabbed by the Toolgun!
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

W, D, H = 900, 300, 2400
SLATE = ("painted_metal", "#1d232b")
GOLD = ("plastic", "#ffcc00")
CYAN = ("plastic", "#00e5ff")
REEL = ("plastic", "#f4f6f9")

PIECE_META = {
    "colliderMode": "box",
    "mass_kg": {"tape_spin": 4.0},
    "no_collider": ["pedestal_stripe"],
    "roles": {
        "pedestal_base": "prop",
        "tape_spin": "secret_tape",
        "pedestal_stripe": "trim",
    },
}


def build():
    # Base plinth + slender holo-emitter mast (stays strictly inside 900 x 300 x 2400)
    plinth = s3d.chamfer(s3d.box("pedestal_base", W, D, 140), 16)
    mast = s3d.at(s3d.box("emitter_mast", 90, 90, 1700), z=140)
    base = s3d.join(plinth, mast)
    s3d.material(base, *SLATE)

    stripe = s3d.material(
        s3d.at(s3d.box("pedestal_stripe", W - 80, D - 20, 36), z=140),
        *GOLD, emission=1.4)

    # Giant floating THPS VHS Cassette at z in [1840, 2400] (820 x 140 x 560 mm)
    # Cut two reel windows through the cassette shell!
    shell = s3d.chamfer(s3d.at(s3d.box("vhs_shell", 820, 140, 560), z=1840), 20)
    reel_l = s3d.at(s3d.extrude("reel_l", s3d.polygon(12, 220), 180), rx=90, x=-200, y=90, z=2120)
    reel_r = s3d.at(s3d.extrude("reel_r", s3d.polygon(12, 220), 180), rx=90, x=200, y=90, z=2120)
    shell = s3d.cut(shell, reel_l, reel_r)
    s3d.material(shell, *CYAN, emission=1.8)

    label = s3d.material(
        s3d.at(s3d.box("vhs_label", 720, 152, 130), z=2220),
        *GOLD, emission=2.0)

    tape = s3d.group("secret_tape_group", shell, label)
    s3d.joint("tape_spin", tape, on=s3d.bbox(base, "+Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("prop_thps_secret_tape", base, stripe, tape)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_thps_secret_tape.glb")
