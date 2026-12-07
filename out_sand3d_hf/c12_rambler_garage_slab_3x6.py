"""c12_rambler_garage_slab_3x6 — 3000 x 6000 x 200 mm single-bay residential garage floor slab.

Oil-flecked `concrete` (#858684) slab with subtle drainage chamfer toward front -Y door edge,
140 mm wide recessed steel-grated trench drain (`steel` #595e64) across y=-2400 mm, and a raised
150 mm tall `concrete` (#7a7c7a) tire-stop curb along the rear +Y wall edge.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 200
SLAB_H = 180
CH = 6

CONCRETE = ("concrete", "#858684")
STEEL = ("steel", "#595e64")
CURB = ("concrete", "#7a7c7a")

PIECE_META = {
    "colliderMode": "trimesh",
}


def build():
    slab = s3d.material(s3d.box("garage_slab", W, L, SLAB_H), *CONCRETE)
    slab = s3d.chamfer(slab, CH, "top side")
    drain = s3d.at(s3d.box("trench_drain", W - 200, 140, 60), y=-2400, z=SLAB_H)
    slab = s3d.cut(slab, drain)
    curb = s3d.material(s3d.at(s3d.box("tire_stop_curb", W, 150, H - SLAB_H),
                               y=L / 2 - 150 / 2, z=SLAB_H), *CURB)
    return s3d.group("c12_rambler_garage_slab", slab, curb)
