"""ss_corridor_cab — 3000 x 3000 x 3000 straight corridor with cabinet bank.

Straight anatomy (floor z 0..200, ceiling z 2800..3000, side walls at
y = +/-1400 with slate base bands z 200..350). A wall-hung cabinet bank sits
against the south wall inner face: chalk body 2600 x 280 x 800 (y -1300..-1020,
z 800..1600) with two slate door fronts 1270 x 20 x 760 proud at the room face
(y -1020..-1000, 60 mm center gap) and two orange handles 60 x 16 x 120 proud
of the doors (y -1000..-984). Twelve boxes, no cuts.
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
        s3d.at(s3d.box("corridor_wall_y+", 3000, 200, 2450), y=1400, z=350), *CHALK, roughness=0.9)
    wall_dn = s3d.material(
        s3d.at(s3d.box("corridor_wall_y-", 3000, 200, 2450), y=-1400, z=350), *CHALK, roughness=0.9)
    band_up = s3d.material(
        s3d.at(s3d.box("corridor_band_y+", 3000, 200, 150), y=1400, z=200), *SLATE)
    band_dn = s3d.material(
        s3d.at(s3d.box("corridor_band_y-", 3000, 200, 150), y=-1400, z=200), *SLATE)

    body = s3d.material(
        s3d.at(s3d.box("cabinet_body", 2600, 280, 800), y=-1160, z=800), *CHALK, roughness=0.9)
    door_l = s3d.material(
        s3d.at(s3d.box("cabinet_door_l", 1270, 20, 760), x=-665, y=-1010, z=820), *SLATE)
    door_r = s3d.material(
        s3d.at(s3d.box("cabinet_door_r", 1270, 20, 760), x=665, y=-1010, z=820), *SLATE)
    handle_l = s3d.material(
        s3d.at(s3d.box("cabinet_handle_l", 60, 16, 120), x=-60, y=-992, z=1140), *ORANGE)
    handle_r = s3d.material(
        s3d.at(s3d.box("cabinet_handle_r", 60, 16, 120), x=60, y=-992, z=1140), *ORANGE)

    return s3d.assembly("ss_corridor_cab", floor, ceiling, wall_up, wall_dn, band_up, band_dn,
                        body, door_l, door_r, handle_l, handle_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_cab_3x3x3.glb")
