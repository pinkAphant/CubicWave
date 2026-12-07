"""plant_snake_mini_shelf — tabletop mini snake plant in mustard ceramic pot.

180x180x340mm, base z=0. 12-facet squat ceramic pot (d=140 h=130, ceramic
#CFA044), dark soil, 7 crisp upright tapered sword blades (h=140..224, 10mm
thick, leaf #3A7341) spanning the full 180mm footprint.
"""
import sand3d as s3d

W, D, H = 180, 180, 340
CERAMIC = ("ceramic", "#CFA044")
SOIL = ("soil", "#3D2A1D")
LEAF = ("leaf", "#3A7341")

POT_H = 130


def build():
    with s3d.facets(12):
        pot = s3d.material(
            s3d.at(s3d.shell(s3d.cylinder("mustard_pot", 140, POT_H), 12,
                             open="+Z"), z=0), *CERAMIC)
        soil = s3d.material(
            s3d.at(s3d.cylinder("soil_bed", 120, 118), z=8), *SOIL)

    blades = []
    # X-wide blades give the 180mm span; Y-wide pair fill the depth; 3 inner
    layout = [
        # (x, y, w, d, h, z0)
        (0, 8, 76, 10, 224, 116),
        (52, 0, 76, 10, 200, 112),
        (-52, 0, 76, 10, 190, 108),
        (0, 52, 10, 76, 210, 114),
        (0, -52, 10, 76, 180, 110),
        (20, 24, 60, 10, 160, 116),
        (-20, -22, 60, 10, 150, 112),
    ]
    for i, (x, y, w, d, h, z0) in enumerate(layout):
        blades.append(s3d.material(
            s3d.at(s3d.wedge("blade_%d" % i, w, d, h, top=max(min(w, d) // 4, 6)),
                   x=x, y=y, z=z0), *LEAF))

    return s3d.assembly("plant_snake_mini_shelf", pot, soil, *blades)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_snake_mini_shelf.glb")
