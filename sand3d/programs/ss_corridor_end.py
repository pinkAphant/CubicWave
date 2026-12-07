"""ss_corridor_end — 3000 x 3000 x 3000 dead-end corridor segment.

Straight corridor anatomy with the +X end closed: side walls along X run
x in [-1500, 1300] (2800, abutting the end wall, no overlap) at y = +/-1400,
each chalk with a slate base band (z 200..350). The end wall along Y at
x = +1400 (y -1500..1500, z 200..2800) is split full-thickness into a slate
base (200..350), an orange hazard stripe (350..550) and a chalk body
(550..2800). Mouth only at -X, 2600 clear. Nine boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)

    wall_up = s3d.material(
        s3d.at(s3d.box("corridor_wall_y+", 2800, 200, 2450), x=-100, y=1400, z=350),
        *CHALK, roughness=0.9)
    wall_dn = s3d.material(
        s3d.at(s3d.box("corridor_wall_y-", 2800, 200, 2450), x=-100, y=-1400, z=350),
        *CHALK, roughness=0.9)
    band_up = s3d.material(
        s3d.at(s3d.box("corridor_band_y+", 2800, 200, 150), x=-100, y=1400, z=200), *SLATE)
    band_dn = s3d.material(
        s3d.at(s3d.box("corridor_band_y-", 2800, 200, 150), x=-100, y=-1400, z=200), *SLATE)

    end_base = s3d.material(
        s3d.at(s3d.box("corridor_endwall_base", 200, 3000, 150), x=1400, z=200), *SLATE)
    end_stripe = s3d.material(
        s3d.at(s3d.box("corridor_endwall_stripe", 200, 3000, 200), x=1400, z=350), *ORANGE)
    end_body = s3d.material(
        s3d.at(s3d.box("corridor_endwall_body", 200, 3000, 2250), x=1400, z=550),
        *CHALK, roughness=0.9)

    return s3d.assembly("ss_corridor_end", floor, ceiling,
                        wall_up, wall_dn, band_up, band_dn,
                        end_base, end_stripe, end_body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_end_3x3x3.glb")
