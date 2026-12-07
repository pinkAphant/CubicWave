"""ss_corridor_straight — 3000 x 3000 x 3000 straight corridor segment.

Floor slab (z 0..200) and ceiling slab (z 2800..3000) span the full tile;
two side walls run along X at y = +/-1400 (z 200..2800), each chalk with a
full-thickness slate base band segment (z 200..350). Mouths at +/-X: 2600
clear between the wall inner faces. Six boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)

    wall_up = s3d.material(
        s3d.at(s3d.box("corridor_wall_y+", 3000, 200, 2450), y=1400, z=350), *CHALK, roughness=0.9)
    wall_dn = s3d.material(
        s3d.at(s3d.box("corridor_wall_y-", 3000, 200, 2450), y=-1400, z=350), *CHALK, roughness=0.9)
    band_up = s3d.material(
        s3d.at(s3d.box("corridor_band_y+", 3000, 200, 150), y=1400, z=200), *SLATE)
    band_dn = s3d.material(
        s3d.at(s3d.box("corridor_band_y-", 3000, 200, 150), y=-1400, z=200), *SLATE)

    return s3d.assembly("ss_corridor_straight", floor, ceiling, wall_up, wall_dn, band_up, band_dn)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_straight_3x3x3.glb")
