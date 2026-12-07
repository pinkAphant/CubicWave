"""Door frame, double 1800 x 2100 opening in a 3000 x 200 module."""
import sand3d as s3d


def build(w=3000, h=3000, t=200, opening=(1800, 2100)):
    ow, oh = opening
    side = (w - ow) / 2
    left = s3d.at(s3d.box("panel_left", side, t, h), x=-(w / 2 - side / 2))
    right = s3d.at(s3d.box("panel_right", side, t, h), x=+(w / 2 - side / 2))
    lintel = s3d.at(s3d.box("lintel", ow, t, h - oh), z=oh)
    return s3d.assembly("frame_double", left, lintel, right)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/frame_double_1800x2100.glb")
