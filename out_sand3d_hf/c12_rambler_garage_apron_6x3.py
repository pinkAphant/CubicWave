"""C12 6000x3000x160 mm sloped concrete residential driveway apron seated at z=0.

Wedge-profiled broom-finish `concrete` (#999a95) pad tapering smoothly from
z=160 mm at the +Y garage threshold down to z=100 mm at the -Y driveway/road
seam, with chamfered side wings and two longitudinal control joints.
"""
import math

import sand3d as s3d

W, D, H = 6000, 3000, 160
CH = 12                              # eave + ridge chamfer
TAPER = 60                           # rise of the 45-degree apron slope
RUN, RISE = 200, TAPER               # 200 run / 60 rise on the +Y face
L = (RUN ** 2 + RISE ** 2) ** 0.5    # 223.606797749979
GROW_W, GROW_H = 2 * CH * RUN / L, CH * RISE / L
CONCRETE = ("concrete", "#999a95")


def build():
    pad = s3d.material(s3d.at(s3d.wedge("driveway_pad", W + GROW_W, D, H + GROW_H, top=TAPER), rz=90),
                       *CONCRETE)
    s3d.chamfer(pad, CH, "bottom side")
    # longitudinal joints on the +X driveway face: the joint frame is +X / +Z, +Y out
    joints = [s3d.at(s3d.box("driveway_joint", 120, D - 240, 120), x=-2260 + i * 100, z=100)
              for i in range(3)]
    pad = s3d.cut(pad, *joints)
    return s3d.assembly("c12_rambler_garage_apron_6x3", pad)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_garage_apron_6x3.glb")
