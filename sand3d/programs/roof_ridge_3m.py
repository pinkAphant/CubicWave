"""C12 ridge cap: 3000 x 400 x 300 sheet-metal cap for the gable ridge.

A 45-degree metal wedge, chamfered eaves, with a 160 x 140 channel cut from
the underside so the cap straddles the ridge seam. Pre-grown by the chamfer
pull-in to land exactly on 400 x 3000 x 300.
"""
import math

import sand3d as s3d

W, D, H = 400, 3000, 300
CH = 12                              # eave + ridge chamfer
#: chamfer pull-in on a profile with 200 run / 300 rise: d*cos on each eave,
#: d*sin off the ridge — measured linear in CH, so pre-grow by exactly that.
RUN, RISE_R = 200, 300
L = (RUN ** 2 + RISE_R ** 2) ** 0.5
GROW_W, GROW_H = 2 * CH * RUN / L, CH * RISE_R / L
METAL = ("painted_metal", "#55524c")


def build():
    cap = s3d.material(s3d.at(s3d.wedge("cap", W + GROW_W, D, H + GROW_H, top=0), rz=90),
                       *METAL)
    s3d.chamfer(cap, CH, "bottom side")
    cap = s3d.cut(cap, s3d.at(s3d.box("ridge_channel", D + 100, 160, 140), z=0))
    return s3d.assembly("roof_ridge_3m", cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/roof_ridge_3m.glb")
