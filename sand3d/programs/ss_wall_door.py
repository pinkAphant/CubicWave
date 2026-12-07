"""ss_wall_door — C12 station walkthrough wall: 3000 x 200 x 3000, doorframe.

1200 x 2100 floor-clear opening framed by panel_left / panel_right / lintel.
Full-thickness orange jamb liners (x = +/-600..640) fill the jamb columns up
to a full-thickness orange head liner (z 2060..2100) under the lintel. Each
part is its own box collider so the walkthrough core stays clear. No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    panel_left = s3d.material(s3d.at(s3d.box("panel_left", 860, 200, 3000), x=-1070),
                              *CHALK, roughness=0.9)
    panel_right = s3d.material(s3d.at(s3d.box("panel_right", 860, 200, 3000), x=1070),
                               *CHALK, roughness=0.9)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 1280, 200, 900), z=2100),
                          *CHALK, roughness=0.9)
    trim_l = s3d.material(s3d.at(s3d.box("door_trim_l", 40, 200, 2060), x=-620), *ORANGE)
    trim_r = s3d.material(s3d.at(s3d.box("door_trim_r", 40, 200, 2060), x=620), *ORANGE)
    trim_head = s3d.material(s3d.at(s3d.box("door_trim_head", 1280, 200, 40), z=2060), *ORANGE)

    return s3d.assembly("ss_wall_door", panel_left, panel_right, lintel,
                        trim_l, trim_r, trim_head)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_door_3x3.glb")
