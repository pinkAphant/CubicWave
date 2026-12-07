"""Karamja open-top banana plantation crate with fruit bunches (780x620x600mm)."""
import sand3d as s3d

PANEL_MAT = ('pine', '#B08954')
FRAME_MAT = ('oak', '#825B34')
TRIM_MAT = ('plastic', '#E8C635')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 780, 74, 48), y=sy * 246, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    box_raw = s3d.at(s3d.box("open_crate_raw", 780, 620, 552), z=48)
    cavity = s3d.at(s3d.box("crate_cavity", 690, 530, 490), z=110)
    parts.append(s3d.material(s3d.cut(box_raw, cavity), *PANEL_MAT))
    for i, (gx, gy) in enumerate(((-160, -90), (0, 60), (160, -60), (-70, 90), (110, 80))):
        item = s3d.at(s3d.chamfer(s3d.box("crate_good_%d" % i, 150, 110, 140), 22), x=gx, y=gy, z=440, rz=i * 19)
        parts.append(s3d.material(item, *TRIM_MAT))
    return s3d.assembly("crate_karamja_banana", *parts)
