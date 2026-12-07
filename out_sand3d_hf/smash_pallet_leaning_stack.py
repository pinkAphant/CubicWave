"""smash_pallet_leaning_stack — 1260x880x620 mm staggered stack of four strapped pine pallets.

Four 1200x800x144 Euro pallets stacked at z=0/144/288/432 with alternating +-3 deg yaw and
small y staggers, bound by twin black plastic tension straps wrapping the stack.
Heavy dynamic prop (88 kg).
"""
import math

import sand3d as s3d

PINE = ("pine", "#c9a06a")
OAK = ("oak", "#9a7a4e")
STRAP = ("plastic", "#1e1e22")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "p0_runner_1",
    "mass_kg": {"p0_runner_1": 88.0},
    "root_extras": {"propRole": "smash_pallet_stack", "socketType": "prop", "contactDots": []},
}

YAWS = (-3, 3, -3, 3)
DYS = (9, -9, 9, -9)


def pallet(idx, z0, yaw, dy):
    parts = []
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))

    def put(box, cx, cy, cz):
        wx, wy = cx * c - cy * s, cx * s + cy * c
        return s3d.at(box, x=round(wx), y=round(wy) + dy, z=cz, rz=yaw)

    for i, yc in enumerate((-345, 0, 345)):
        parts.append(s3d.material(put(s3d.box(f"p{idx}_runner_{i}", 1200, 110, 22), 0, yc, z0), *PINE))
    for i, xc in enumerate((-545, 0, 545)):
        parts.append(s3d.material(put(s3d.box(f"p{idx}_bar_{i}", 110, 800, 100), xc, 0, z0 + 22), *OAK))
    for i, yc in enumerate((-320, -107, 107, 320)):
        parts.append(s3d.material(put(s3d.box(f"p{idx}_plank_{i}", 1200, 120, 22), 0, yc, z0 + 122), *PINE))
    return parts


def build():
    parts = []
    for idx in range(4):
        parts.extend(pallet(idx, idx * 144, YAWS[idx], DYS[idx]))
    # twin tension straps hugging the stack (bands at y=+-300 touch the yawed runner ends)
    for i, yc in enumerate((-300, 300)):
        for j, xc in enumerate((-620, 620)):
            parts.append(s3d.material(s3d.at(s3d.box(f"strap_{i}_side_{j}", 20, 40, 570), x=xc, y=yc, z=2), *STRAP))
        parts.append(s3d.material(s3d.at(s3d.box(f"strap_{i}_top", 1260, 40, 10), y=yc, z=572), *STRAP))
        parts.append(s3d.material(s3d.at(s3d.box(f"strap_{i}_buckle", 80, 40, 38), x=200, y=yc, z=582), *STRAP))
    return s3d.assembly("smash_pallet_leaning_stack", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_pallet_leaning_stack.glb")
