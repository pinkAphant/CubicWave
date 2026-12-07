"""Standard solid wall: 3000 x 3000 x 200 mm. One program per piece."""
import sand3d as s3d


def build(w=3000, h=3000, t=200):
    return s3d.box("wall_solid", w, t, h)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_solid_3x3x200mm.glb")
