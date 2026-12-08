"""ev_bleacher_sideline_first_aid_tent — 2400x2400x2650 mm sideline first aid tent.

White fabric emergency pop-up canopy marked with red cross panels, housing a
folding aluminium stretcher cot, seated at z=0.
"""
import sand3d as s3d

FABRIC = ("fabric", "#f2f4f6")
RED = ("painted_metal", "#d6342c")
ALU = ("aluminium", "#c8d0d8")
STEEL = ("steel", "#3a4048")

W, D, H = 2400, 2400, 2650


def build():
    parts = []
    # four corner canopy posts
    for i, (px, py) in enumerate(((-1120, -1120), (1120, -1120), (-1120, 1120), (1120, 1120))):
        parts.append(s3d.material(s3d.at(s3d.box("canopy_post_%d" % i, 80, 80, 2200), x=px, y=py, z=0), *STEEL))
    # hip roof: two pitched fabric slabs meeting at the ridge
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.material(s3d.at(s3d.box("canopy_roof_%d" % i, W, 1420, 60), y=sy * 640, z=2400, rx=-sy * 21), *FABRIC))
    # ridge cap beam
    parts.append(s3d.material(s3d.at(s3d.box("ridge_cap", W, 120, 60), z=2590), *FABRIC))
    # red cross panels on the front and back valances
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.material(s3d.at(s3d.box("cross_v_%d" % i, 120, 30, 420), y=sy * 1180, z=1900), *RED))
        parts.append(s3d.material(s3d.at(s3d.box("cross_h_%d" % i, 420, 30, 120), y=sy * 1180, z=2050), *RED))
    # folding aluminium stretcher cot
    parts.append(s3d.material(s3d.at(s3d.box("stretcher_frame", 2000, 700, 60), z=420), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("stretcher_pad", 1900, 620, 80), z=480), *FABRIC))
    for i, (lx, ly) in enumerate(((-850, -280), (850, -280), (-850, 280), (850, 280))):
        parts.append(s3d.material(s3d.at(s3d.box("stretcher_leg_%d" % i, 60, 60, 420), x=lx, y=ly, z=0), *ALU))
    return s3d.assembly("ev_bleacher_sideline_first_aid_tent", *parts)
