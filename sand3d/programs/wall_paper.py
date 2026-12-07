"""Paper-thin placeholder panel: 3000 x 3000 x 4 mm. One program per piece."""
import sand3d as s3d


def build(w=3000, h=3000, t=4):
    """One sheet on the 3000 module: tile it first, replace it later."""
    return s3d.box("wall_paper", w, t, h)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_paper_3x3x4mm.glb")
