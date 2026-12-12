"""Wall mirror, 21 x 36 in, 3 in border of 3/4 in poplar, 1/4 in mirror in a 1/4 x 1/4 in rabbet,
1/4 in plywood backer 3/4 in past the mirror on every side.

Piece ID: `mirror_wall_poplar_21x36`
Target bounding-box extents (sorted mm): 33 x 533 x 914 mm (floor seated at z = 0)
Articulation: static rigid assembly

Sizes (Fine Woodworking forum, "How to frame a bathroom mirror": the poster's frame, gdblake's rabbet and backer):
  outer 21 x 36 in -> 533 x 914; border 3 in -> 76; stock 3/4 in -> 19
  sight opening = outer - 2 x border -> 381 x 762, cut through
  rabbet 1/4 x 1/4 in -> 6 x 6, from the back -> mirror pocket 393 x 774
  backer extends 3/4 in past the mirror -> 19 -> 431 x 812
Departure from the source: the mirror (1/4 in) and the backer (1/4 in) are 10 mm here, the sand3d
training floor. The rabbet stays 6 deep, so the mirror stands 4 mm proud of the frame back and the
backer sits on the mirror.
Front is -Y.
"""
import sand3d as s3d

POPLAR = ('birch', '#e9e1cf')
MIRROR = ('chrome', '#d6dbe0')
PLY = ('birch', '#c9a97a')


def part(name, x0, y0, z0, x1, y1, z1, mat):
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor='-X-Y-Z')
    return s3d.material(ob, *mat)


def build():
    frame = part('mirror_frame', 0, 0, 0, 533, 19, 914, POPLAR)
    sight = s3d.box('mirror_sight_cut', 381, 59, 762)        # through, 20 mm past both faces
    s3d.at(sight, x=76, y=-20, z=76, anchor='-X-Y-Z')
    rabbet = s3d.box('mirror_rabbet_cut', 393, 26, 774)      # 6 mm deep from the back face
    s3d.at(rabbet, x=70, y=13, z=70, anchor='-X-Y-Z')
    frame = s3d.cut(frame, sight, rabbet)

    glass = part('mirror_glass', 70, 13, 70, 463, 23, 844, MIRROR)
    backer = part('mirror_backer', 51, 23, 51, 482, 33, 863, PLY)

    return s3d.assembly('mirror_wall_poplar_21x36', frame, glass, backer)
