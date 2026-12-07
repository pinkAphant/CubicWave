"""ss_corridor_service — 3000 x 3000 x 3000 straight corridor with conduit run.

Straight anatomy (floor z 0..200, ceiling z 2800..3000, side walls at
y = +/-1400 with slate base bands z 200..350). A teal octagonal conduit
polygon(8,196) sweeps along X at y = -1152, z = 800 from x -1300..1300
(2600 long, 50 mm off the south wall inner face); two slate brackets
60 x 60 x 80 at x = +/-1000 span y -1300..-1240 from the wall inner face
to the pipe surface at pipe-axis height (z 760..840). Eight boxes + one
octagon sweep, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")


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

    conduit = s3d.material(
        s3d.sweep("corridor_conduit", s3d.polygon(8, 196),
                  [(-1300, -1152, 800), (1300, -1152, 800)]), *TEAL)
    bracket_l = s3d.material(
        s3d.at(s3d.box("corridor_bracket_l", 60, 60, 80), x=-1000, y=-1270, z=760), *SLATE)
    bracket_r = s3d.material(
        s3d.at(s3d.box("corridor_bracket_r", 60, 60, 80), x=1000, y=-1270, z=760), *SLATE)

    return s3d.assembly("ss_corridor_service", floor, ceiling, wall_up, wall_dn, band_up, band_dn,
                        conduit, bracket_l, bracket_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_service_3x3x3.glb")
