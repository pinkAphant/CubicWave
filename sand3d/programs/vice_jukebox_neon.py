"""vice_jukebox_neon — arched Wurlitzer silhouette (900 x 650 x 1520, 90 kg).

Walnut cabinet "body" drawn as a side-keyed profile: straight sides to 1180, one
arc over the crown through (0, 1520) (split at the apex so the top is exact), cut
with the inner arch window; a pink glowing arch panel sits deep in the window and
pink + gold neon tubes trace the silhouette on the front face. No joints.
"""
import json
import math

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

W, D, H = 900, 650, 1520
# outer crown: circle through (+/-450, 1180) and (0, 1520)
K = (H * H - 450 * 450 - 1180 * 1180) / (2 * (H - 1180))       # 1052.206
R = H - K                                                      # 467.794
ANG = math.degrees(math.atan2(1180 - K, 450))                  # 15.854
# inner window: circle through (+/-300, 900) and (0, 1150)
K2, R2 = 845.0, 305.0
ANG2 = math.degrees(math.atan2(55, 300))                       # 10.392

OUTER = lambda: s3d.poly([(-450, 0), (-450, 1180),
                          s3d.arc((0, K), R, 180 - ANG, 90),
                          s3d.arc((0, K), R, 90, ANG),
                          (450, 1180), (450, 0)])
INNER = lambda: s3d.poly([(-300, 0), (-300, 900),
                          s3d.arc((0, K2), R2, 180 - ANG2, 90),
                          s3d.arc((0, K2), R2, 90, ANG2),
                          (300, 900), (300, 0)])

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 90.0},
    "root_extras": {
        "propRole": "jukebox_neon",
        "socketType": "floor",
        "contactDots": [
            {"role": "hand_r", "pos": [0.12, 0.09, 0.33]},
            {"role": "foot_l", "pos": [-0.15, -0.76, 0.43]},
            {"role": "foot_r", "pos": [0.15, -0.76, 0.43]},
        ],
    },
}


def build():
    shell = s3d.extrude("body", OUTER(), 650)
    shell = s3d.at(shell, rx=90, y=325)               # z 0..1520, y -325..325
    shell = s3d.cut(shell, s3d.at(s3d.extrude("window_cut", INNER(), 700),
                                  rx=90, y=325))      # through cut
    body = s3d.material(shell, "walnut")

    # pink arch glow, recessed 45 behind the front face
    glow = s3d.extrude("arch_glow", INNER(), 30)
    glow = s3d.at(glow, rx=90, y=-45)                 # y -75..-45
    s3d.material(glow, "plastic", color="#ff2d95", emission=1.5)

    # pink neon tracing the outer crown, flush-set 16 inside the silhouette
    pts = []
    for i in range(13):
        a = math.radians(164.15 - (164.15 - 15.85) * i / 12)
        pts.append(((R - 16) * math.cos(a), -310, K + (R - 16) * math.sin(a)))
    trim_pink = s3d.wire("trim_pink", pts, 28)
    s3d.material(trim_pink, "plastic", color="#ff2d95", emission=1.5)

    # gold tubes flanking the arch
    trim_gold = s3d.wire("trim_gold", [(-400, -310, 60), (-400, -310, 1100)], 24)
    trim_gold = s3d.join(trim_gold, s3d.wire("trim_gold", [(400, -310, 60),
                                                           (400, -310, 1100)], 24))
    s3d.material(trim_gold, "brass")
    s3d.material(trim_gold, "brass", emission=1.2)

    return s3d.assembly("vice_jukebox_neon", body, glow, trim_pink, trim_gold)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/vice_jukebox_neon.glb")
