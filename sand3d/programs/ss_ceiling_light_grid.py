"""ss_ceiling_light_grid — 3000 x 3000 x 200 ceiling tile with a light grid.

Chalk slab 3000 x 3000 x 160 (z 40..200); four 1300 x 100 x 40 light strips
(z 0..40, #bffaf2, emission 0.8) at x +/-750, y +/-750 hang below the slab,
abutting its underside, joined as light_strips (no_collider).
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
LIGHT = ("light", "#bffaf2")

PIECE_META = {"no_collider": ["light_strips"]}


def build():
    slab = s3d.material(s3d.at(s3d.box("ceiling_slab", 3000, 3000, 160), z=40),
                        *CHALK, roughness=0.9)
    strips = s3d.material(s3d.at(s3d.box("light_strips", 1300, 100, 40), x=750, y=750),
                          *LIGHT, emission=0.8)
    for x in (-750, 750):
        for y in (-750, 750):
            if (x, y) == (750, 750):
                continue
            strips = s3d.join(strips, s3d.material(
                s3d.at(s3d.box("light_strip", 1300, 100, 40), x=x, y=y),
                *LIGHT, emission=0.8))

    return s3d.assembly("ss_ceiling_light_grid", slab, strips)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ceiling_light_grid_3x3x0.2.glb")
