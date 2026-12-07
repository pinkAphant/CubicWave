"""ss_corridor_door — 3000 x 3000 x 3000 straight corridor, doorway in north wall.

Straight anatomy (floor z 0..200, ceiling z 2800..3000, plain south wall at
y = -1400); the north wall at y = +1400 carries a 1200 x 2100 floor-clear
doorway (x -600..600, z 200..2300) split into panel_left / panel_right /
lintel (lintel z 2300..2800). Three full-thickness orange liners flush in the
reveal: jambs x +/-[600, 640] (z 200..2260) and a head z 2260..2300 spanning
x -640..640, each its own part so the walkthrough core stays clear. Nine
boxes, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    floor = s3d.material(s3d.box("corridor_floor", 3000, 3000, 200), *CHALK, roughness=0.9)
    ceiling = s3d.material(
        s3d.at(s3d.box("corridor_ceiling", 3000, 3000, 200), z=2800), *CHALK, roughness=0.9)
    south = s3d.material(
        s3d.at(s3d.box("corridor_wall_ym", 3000, 200, 2600), y=-1400, z=200), *CHALK, roughness=0.9)

    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", 860, 200, 2600), x=-1070, y=1400, z=200), *CHALK, roughness=0.9)
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", 860, 200, 2600), x=1070, y=1400, z=200), *CHALK, roughness=0.9)
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", 1200, 200, 500), y=1400, z=2300), *CHALK, roughness=0.9)

    trim_l = s3d.material(
        s3d.at(s3d.box("door_trim_l", 40, 200, 2060), x=-620, y=1400, z=200), *ORANGE)
    trim_r = s3d.material(
        s3d.at(s3d.box("door_trim_r", 40, 200, 2060), x=620, y=1400, z=200), *ORANGE)
    trim_head = s3d.material(
        s3d.at(s3d.box("door_trim_head", 1280, 200, 40), y=1400, z=2260), *ORANGE)

    return s3d.assembly("ss_corridor_door", floor, ceiling, south,
                        panel_left, panel_right, lintel,
                        trim_l, trim_r, trim_head)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_corridor_door_3x3x3.glb")
