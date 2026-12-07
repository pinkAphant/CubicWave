"""C12 square foundation: 3000 x 3000 x 200 concrete deck, 4 snap edges.

One chamfered slab carrying the C12 seam detail: a cross of expansion joints
on the top face and four 120 mm snap sockets sunk 20 mm at the corners, one
inside each 3000 mm snap edge.
"""
import sand3d as s3d

W, D, T = 3000, 3000, 200
CH = 25                       # top rim chamfer
CONCRETE = ("concrete", "#9a958a")


def build():
    slab = s3d.material(s3d.box("slab", W, D, T), *CONCRETE)
    s3d.chamfer(slab, CH, "top side")
    joints = [s3d.at(s3d.box("joint_x", W + 100, 40, 14), z=T - 12),
              s3d.at(s3d.box("joint_y", 40, D + 100, 14), z=T - 12)]
    sockets = [s3d.at(s3d.cylinder("socket", 120, 40), x=sx, y=sy, z=T - 20)
               for sx in (-1300, 1300) for sy in (-1300, 1300)]
    slab = s3d.cut(slab, *joints, *sockets)
    return s3d.assembly("found_sq_3x3", slab)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/foundation_square_3x3.glb")
