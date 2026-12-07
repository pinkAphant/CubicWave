"""ss_ceiling_duct — 3000 x 3000 x 200 ceiling tile with an X-run duct.

Chalk slab 3000 x 3000 x 160 (z 40..200); a 400-deep duct (z 0..40, y
200..600) runs along X as three abutting segments — slate 1150 / teal 300 /
slate 1150 — spanning x -1300..1300. Four parts, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")


def build():
    slab = s3d.material(s3d.at(s3d.box("ceiling_slab", 3000, 3000, 160), z=40),
                        *CHALK, roughness=0.9)
    duct_l = s3d.material(s3d.at(s3d.box("duct_l", 1150, 400, 40), x=-725, y=400), *SLATE)
    duct_mid = s3d.material(s3d.at(s3d.box("duct_mid", 300, 400, 40), y=400), *TEAL)
    duct_r = s3d.material(s3d.at(s3d.box("duct_r", 1150, 400, 40), x=725, y=400), *SLATE)

    return s3d.assembly("ss_ceiling_duct", slab, duct_l, duct_mid, duct_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ceiling_duct_3x3x0.2.glb")
