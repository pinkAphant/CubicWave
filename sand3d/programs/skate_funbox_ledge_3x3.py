"""skate_funbox_ledge_3x3 — 3000 x 3000 x 950 C12 Street Funbox, Manual Pad & Hubba Ledge.

200 mm C12 concrete plaza slab topped by a two-way street pyramid/manual pad
(rising from z = 200 to z = 550 deck across x in [-1350, 1350], y in [-1100, 1100])
flanked on the rear edge by a raised granite hubba grind ledge (z up to 950) with
twin brushed steel angle-iron coping edges.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 950
SLAB_H = 200
PAD_H = 550

CONCRETE = ("concrete", "#d8d4c8")
GRANITE = ("marble", "#363c45")
COPING = ("chrome", "#c8d0d8")
TEAL = ("painted_metal", "#16a89b")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["coping_front", "coping_top", "teal_stripe"],
    "roles": {
        "plaza_slab": "skate_slab",
        "funbox_pad": "skate_funbox",
        "hubba_wall": "grind_ledge",
        "coping_front": "grind_coping",
        "coping_top": "grind_coping",
        "teal_stripe": "trim",
    },
}


def build():
    slab = s3d.material(s3d.box("plaza_slab", W, D, SLAB_H), *CONCRETE)
    s3d.chamfer(slab, 16, "top side")

    # Trapezoidal manual pad in (X, Z) extruded along Y by 1800 mm (y in [-1050, +750])
    pad_pts = [
        (-1350, 0),
        (1350, 0),
        (750, PAD_H - SLAB_H),
        (-750, PAD_H - SLAB_H),
    ]
    pad = s3d.at(s3d.extrude("funbox_pad", s3d.poly(pad_pts), 1800),
                 rx=90, y=750, z=SLAB_H)
    pad = s3d.material(pad, *CONCRETE)

    # Granite hubba ledge along the +Y side of the manual pad (z = 200..950 -> top at 950)
    hubba = s3d.material(
        s3d.at(s3d.box("hubba_wall", 2200, 420, H - SLAB_H), y=960, z=SLAB_H),
        *GRANITE)
    s3d.chamfer(hubba, 10, "top side")

    # Steel angle-iron coping on both the lower pad edge and upper hubba edge
    coping_front = s3d.material(
        s3d.at(s3d.box("coping_front", 1500, 44, 34), y=-1030, z=PAD_H - 30),
        *COPING)
    coping_top = s3d.material(
        s3d.at(s3d.box("coping_top", 2208, 46, 36), y=750, z=H - 36),
        *COPING)
    teal_stripe = s3d.material(
        s3d.at(s3d.box("teal_stripe", 2208, 428, 36), y=960, z=SLAB_H + 140),
        *TEAL)

    return s3d.assembly("skate_funbox_ledge_3x3", slab, pad, hubba,
                        coping_front, coping_top, teal_stripe)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_funbox_ledge_3x3.glb")
