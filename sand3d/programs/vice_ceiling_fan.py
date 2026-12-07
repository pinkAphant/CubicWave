"""vice_ceiling_fan — bodega ceiling fan (1200 x 1200 x 450, 9 kg).

Cream motor assembly "body" (canopy dome, rod, motor drum, cap); four chamfered
palm-green blades with arms hang on the house-law-7 spin joint: kind revolute,
axis Z, range (0, 360) — one exact turn per toggle. Blades tip the piece down to
z 0 and the canopy closes it at 450. Ceiling socket, no IK dots.
"""
import json

import sand3d as s3d
from sand3d import materials as _smat

# --- exporter compatibility (see swarm report): look() pops "kind" but
# export_khr._density() reads it back — restore it in memory only.
if not getattr(_smat.look, "_kind_patch", False):
    _orig_look = _smat.look
    def _look_with_kind(tag):
        values = _orig_look(tag)
        if tag is not None and "kind" not in values:
            values["kind"] = json.loads(tag).get("kind")
        return values
    _look_with_kind._kind_patch = True
    _smat.look = _look_with_kind

W, D, H = 1200, 1200, 450
CREAM = ("painted_metal", "#f0e9d8")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 9.0, "fan_spin": 2.0},
    "root_extras": {
        "propRole": "ceiling_fan",
        "socketType": "ceiling",
        "contactDots": [],
    },
}


def build():
    canopy = s3d.dome("body", 220, 70)                 # z 380..450
    canopy = s3d.at(canopy, z=380)
    rod = s3d.at(s3d.cylinder("rod", 50, 210), z=170)  # 170..380
    body = s3d.join(canopy, rod)
    body = s3d.join(body, s3d.at(s3d.cylinder("motor", 300, 106), z=64))   # 64..170
    body = s3d.join(body, s3d.at(s3d.cylinder("motor_cap", 320, 20), z=44))  # 44..64
    s3d.material(body, *CREAM)

    # four chamfered blades + arms, one green node, spinning about the rod axis
    blades = None
    for a, ca, sa in ((0, 1, 0), (90, 0, 1), (180, -1, 0), (270, 0, -1)):
        blade = s3d.chamfer(s3d.box("blade", 350, 150, 20), 25)
        blade = s3d.at(blade, rz=a, x=425 * ca, y=425 * sa, z=0)   # 0..20
        arm = s3d.at(s3d.box("arm", 220, 36, 16),
                     rz=a, x=240 * ca, y=240 * sa, z=12)
        blades = blade if blades is None else s3d.join(blades, blade)
        blades = s3d.join(blades, arm)
    s3d.material(blades, "plastic", color="#2e8b57")
    # axis line through the body's +Z corner (0, 0, 450): one exact turn
    s3d.joint("fan_spin", blades, on=s3d.bbox(body, "+Z"), axis="Z", range=(0, 360))

    return s3d.assembly("vice_ceiling_fan", body, blades)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_ceiling_fan.glb")
