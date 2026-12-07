"""light_pole_12gon — 600 x 1400 x 5400 12-gon Highway & City Streetlight (L_LightPole_12gon.glb).

Built on the 12-gon cyclotomic profile: 600 x 600 mm bolted concrete base pedestal,
tapered 12-gon galvanized steel pole rising to z = 5400 mm, cantilevered 800 mm
outreach mast arm toward +Y (total Y span 1400 mm), and a hooded cobra-head LED /
sodium luminaire with emissive lens.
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

W, D, H = 600, 1400, 5400
CONCRETE = ("concrete", "#9a958a")
STEEL = ("painted_metal", "#4a525d")
LAMP = ("plastic", "#ffe8a3")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 140.0},
    "colliderMode": "box",
    "no_collider": ["luminaire_glow"],
    "root_extras": {
        "propRole": "light_pole_12gon",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    # Pedestal centered at y = -400 so y spans [-700, +700] = 1400 mm, x spans [-300, +300] = 600 mm
    base = s3d.chamfer(s3d.at(s3d.box("body", 600, 600, 500), y=-400), 24)
    collar = s3d.at(s3d.extrude("collar", s3d.polygon(12, 340), 220), y=-400, z=500)
    shaft = s3d.at(s3d.extrude("shaft", s3d.polygon(12, 220), 4500), y=-400, z=720)
    cap = s3d.at(s3d.extrude("cap", s3d.polygon(12, 260), 180), y=-400, z=5220)
    arm = s3d.at(s3d.box("mast_arm", 120, 1100, 120), y=150, z=5180)
    hood = s3d.chamfer(s3d.at(s3d.box("hood", 360, 520, 110), y=440, z=5120), 18)
    body = s3d.join(base, collar, shaft, cap, arm, hood)
    s3d.material(body, *STEEL)

    glow = s3d.at(s3d.box("luminaire_glow", 300, 420, 36), y=440, z=5090)
    s3d.material(glow, *LAMP, emission=2.2)

    return s3d.assembly("light_pole_12gon", body, glow)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/L_LightPole_12gon.glb")
