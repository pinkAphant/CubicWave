"""ss_floor_grate — 3000 x 3000 x 200 slatted floor deck.

Slate deck slab 3000 x 3000 x 40 (z 0..40) carries six steel grate slats
3000 x 300 x 160 (z 40..200) with 240 mm gaps: slat y ranges
[-1500,-1200], [-960,-660], [-420,-120], [120,420], [660,960], [1200,1500].
Seven parts, no cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")

SLAT_Y0 = (-1500, -960, -420, 120, 660, 1200)   # each slat's -Y edge


def build():
    deck = s3d.material(s3d.box("floor_deck", 3000, 3000, 40), *SLATE)
    slats = []
    for i, y0 in enumerate(SLAT_Y0):
        slats.append(s3d.material(
            s3d.at(s3d.box(f"grate_slat_{i + 1}", 3000, 300, 160), y=y0 + 150, z=40), *STEEL))

    return s3d.assembly("ss_floor_grate", deck, *slats)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_floor_grate_3x3x0.2.glb")
