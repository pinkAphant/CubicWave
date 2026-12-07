"""C12 upper-story square floor/ceiling deck: 3000 x 3000 x 200 wood deck.

Pine deck on the 3000 mm module: chamfered rim, ten plank grooves scored
across the top every 300 mm, and five joist channels relieved 25 mm into the
underside so the ceiling reads as framed wood.
"""
import sand3d as s3d

W, D, T = 3000, 3000, 200
CH = 15
PINE = ("pine", "#b08a5a")


def build():
    deck = s3d.material(s3d.box("deck", W, D, T), *PINE)
    s3d.chamfer(deck, CH, "top side")
    planks = [s3d.at(s3d.box("plank_line", W + 100, 8, 15), y=-1200 + 300 * i, z=T - 10)
              for i in range(9)]
    joists = [s3d.at(s3d.box("joist", W + 100, 60, 40), y=-1200 + 600 * i, z=-15)
              for i in range(5)]
    deck = s3d.cut(deck, *planks, *joists)
    return s3d.assembly("floor_sq_3x3", deck)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/floor_square_3x3.glb")
