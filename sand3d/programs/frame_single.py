"""Door frame, single 900 x 2100 opening in a 3000 x 200 module.

Three named parts, no overlap: left panel, right panel, lintel. The left panel's
inner edge is the hinge line the leaf joint reads (see door_hinged_single.py).
"""
import sand3d as s3d

OW, OH = 900, 2100  # opening


def build(w=3000, h=3000, t=200, opening=(OW, OH)):
    ow, oh = opening
    side = (w - ow) / 2
    left = s3d.at(s3d.box("panel_left", side, t, h), x=-(w / 2 - side / 2))
    right = s3d.at(s3d.box("panel_right", side, t, h), x=+(w / 2 - side / 2))
    lintel = s3d.at(s3d.box("lintel", ow, t, h - oh), z=oh)
    return s3d.assembly("frame_single", left, lintel, right)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/frame_single_900x2100.glb")
