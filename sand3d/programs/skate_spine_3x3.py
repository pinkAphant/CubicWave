"""skate_spine_3x3 — 3000 x 3000 x 1500 C12 Back-to-Back Spine Transfer.

Symmetric double transition on a 3000 x 3000 x 200 slab: both sides rise from
z = 200 at y = +/-1300 along R = 1300 mm circular arcs to meet at a central
z = 1500 spine ridge (y = 0) crowned with a 70 mm galvanized steel coping pipe
and safety-orange hazard end caps.
"""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 1500
SLAB_H = 200
R = 1300
N_SEG = 14

CONCRETE = ("concrete", "#d8d4c8")
ORANGE = ("painted_metal", "#d85a2a")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["spine_cap_l", "spine_cap_r"],
    "roles": {
        "spine_body": "skate_transition",
        "spine_coping": "grind_coping",
        "spine_cap_l": "trim",
        "spine_cap_r": "trim",
    },
}


def _profile_pts():
    pts = [(0, -D / 2), (0, D / 2), (SLAB_H, D / 2), (SLAB_H, R)]
    # +Y transition from y = +1300 down to y = +60 at z = 1470
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (i / N_SEG)
        y = R * (1.0 - math.sin(ang))
        z = SLAB_H + (H - SLAB_H - 30) * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(max(45.0, y), 3)))
    pts.append((H - 30, 45))
    pts.append((H - 30, -45))
    # -Y transition from y = -45 out to y = -1300
    for i in range(N_SEG - 1, 0, -1):
        ang = (math.pi / 2.0) * (i / N_SEG)
        y = -R * (1.0 - math.sin(ang))
        z = SLAB_H + (H - SLAB_H - 30) * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(min(-45.0, y), 3)))
    pts.extend([(SLAB_H, -R), (SLAB_H, -D / 2)])
    return pts


def build():
    body = s3d.at(s3d.extrude("spine_body", s3d.poly(_profile_pts()), W),
                  ry=-90, x=W / 2)
    body = s3d.material(body, *CONCRETE)

    # Central steel coping crowning the spine up to exact z = 1500
    coping = s3d.material(
        s3d.at(s3d.extrude("spine_coping", s3d.polygon(12, 70), W - 8),
               ry=90, x=-(W - 8) / 2, y=0, z=H - 35),
        *COPING)

    cap_l = s3d.material(
        s3d.at(s3d.box("spine_cap_l", 24, 120, 120), x=-W / 2 + 16, y=0, z=H - 160),
        *ORANGE)
    cap_r = s3d.material(
        s3d.at(s3d.box("spine_cap_r", 24, 120, 120), x=W / 2 - 16, y=0, z=H - 160),
        *ORANGE)

    return s3d.assembly("skate_spine_3x3", body, coping, cap_l, cap_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_spine_3x3.glb")
