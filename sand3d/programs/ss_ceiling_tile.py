"""ss_ceiling_tile — C12 station ceiling tile: 3000 x 3000 x 200 chalk bulkhead.

Chalk slab (z 20..200) with an 8 mm chamfered top rim and two teal
1400 x 80 x 20 light strips seated under its bottom face at y = +/-900
(z 0..20, no_collider part light_strips). No rib or trough cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
LIGHT = ("light", "#bffaf2")

PIECE_META = {"no_collider": ["light_strips"]}


def build():
    deck = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("ceiling_deck", 3000, 3000, 180), 8, "top side"), z=20),
        *CHALK, roughness=0.9)

    strips = []
    for sy in (-1, 1):
        strip = s3d.at(s3d.box("light_strips" if not strips else "light_strip", 1400, 80, 20),
                       y=900 * sy)
        strips.append(s3d.material(strip, *LIGHT, emission=0.8))
    light_strips = s3d.join(*strips)

    return s3d.assembly("ss_ceiling_tile", deck, light_strips)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ceiling_tile_3x3.glb")
