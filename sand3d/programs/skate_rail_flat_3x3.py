"""skate_rail_flat_3x3 — 3000 x 3000 x 680 C12 Street Plaza Slab + Round Flatbar Rail.

200 mm C12 concrete plaza slab with scored 1500 mm expansion joints, crowned by a
2600 mm safety-orange and chrome round flatbar grind rail (top at z = 680 mm,
480 mm above the 200 mm deck) on twin welded baseplates.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 680
SLAB_H = 200
RAIL_LEN = 2600
RAIL_D = 64

CONCRETE = ("concrete", "#d8d4c8")
ORANGE = ("painted_metal", "#d85a2a")
COPING = ("chrome", "#c8d0d8")
STEEL = ("steel", "#23282d")

PIECE_META = {
    "colliderMode": "box",
    "no_collider": ["baseplate_l", "baseplate_r"],
    "roles": {
        "plaza_slab": "skate_slab",
        "grind_bar": "grind_rail",
        "post_l": "grind_post",
        "post_r": "grind_post",
        "baseplate_l": "trim",
        "baseplate_r": "trim",
    },
}


def build():
    slab = s3d.material(s3d.box("plaza_slab", W, D, SLAB_H), *CONCRETE)
    s3d.chamfer(slab, 16, "top side")
    slab = s3d.cut(
        slab,
        s3d.at(s3d.box("jx", W + 40, 28, 12), z=SLAB_H - 10),
        s3d.at(s3d.box("jy", 28, D + 40, 12), z=SLAB_H - 10),
    )

    # Twin welded steel baseplates & posts at x = +/-950
    baseplate_l = s3d.material(
        s3d.at(s3d.box("baseplate_l", 260, 220, 18), x=-950, z=SLAB_H),
        *STEEL)
    baseplate_r = s3d.material(
        s3d.at(s3d.box("baseplate_r", 260, 220, 18), x=950, z=SLAB_H),
        *STEEL)
    post_l = s3d.material(
        s3d.at(s3d.box("post_l", 54, 54, H - SLAB_H - RAIL_D), x=-950, z=SLAB_H),
        *ORANGE)
    post_r = s3d.material(
        s3d.at(s3d.box("post_r", 54, 54, H - SLAB_H - RAIL_D), x=950, z=SLAB_H),
        *ORANGE)

    # Chrome flatbar tube with top at exact z = 680
    bar = s3d.material(
        s3d.at(s3d.extrude("grind_bar", s3d.polygon(12, RAIL_D), RAIL_LEN),
               ry=90, x=-RAIL_LEN / 2, y=0, z=H - RAIL_D / 2),
        *COPING)

    return s3d.assembly("skate_rail_flat_3x3", slab, bar, post_l, post_r,
                        baseplate_l, baseplate_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_rail_flat_3x3.glb")
