"""awning_metal_window_1500 — 1500x750x560 mm fixed rigid mid-century striped exterior shade awning.

Sloped canopy of alternating forest green (`painted_metal` #2f5e44) and cream
(`painted_metal` #f0eadc) louvered metal ribs, scalloped front valance drip edge,
slatted triangular side cheeks, and two thin `steel` (#3a4046) wall-mount flange
strips. Seated at z=0; canopy spans x +-750, y +-375, z 0..560.
"""
import math

import sand3d as s3d

W, D, H = 1500, 750, 560

GREEN = ("painted_metal", "#2f5e44")
CREAM = ("painted_metal", "#f0eadc")
STEEL = ("steel", "#3a4046")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "canopy_rib_3",
    "mass_kg": {"canopy_rib_3": 18.0},
    "root_extras": {"propRole": "awning_metal_window", "socketType": "window", "contactDots": []},
}


def rib_profile():
    # (world y, world z): full-height front edge, sloped underside up to the wall
    return s3d.poly([(-375, 0), (-375, 420), (375, 560), (375, 500)])


def valance_profile():
    pts = [(-750, 180), (750, 180), (750, 40)]
    for k in range(5):
        cx = 600 - 300 * k
        for i in range(1, 8):
            t = math.pi * i / 8.0
            pts.append((cx + 150 * math.cos(t), 40 - 38 * math.sin(t)))
    pts.append((-750, 40))
    return s3d.poly(pts)


def build():
    parts = []

    # seven alternating louvered ribs
    for i, xc in enumerate(range(-690, 691, 230)):
        rib = s3d.extrude(f"canopy_rib_{i}", rib_profile(), 60)
        rib = s3d.at(rib, rx=90, rz=90, x=xc - 30, y=0, z=0)
        parts.append(s3d.material(rib, *(GREEN if i % 2 == 0 else CREAM)))

    # scalloped front valance drip edge (recessed 4 mm behind the rib front faces)
    val = s3d.extrude("valance", valance_profile(), 24)
    val = s3d.at(val, rx=90, x=0, y=-347, z=0)
    parts.append(s3d.material(val, *GREEN))

    # slatted triangular side cheeks
    for side, xc in (("west", -730), ("east", 730)):
        for k, (zc, ln, yc) in enumerate(((440, 449, 37), (480, 296, 174), (520, 135, 307))):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"cheek_{side}_slat_{k}", 40, ln, 30), x=xc, y=yc, z=zc - 15),
                *CREAM))

    # steel wall-mount flange strips under the outer ribs
    for side, xc in (("west", -460), ("east", 460)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"flange_{side}", 80, 16, 520), x=xc, y=363, z=0), *STEEL))

    return s3d.assembly("awning_metal_window_1500", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/awning_metal_window_1500.glb")
