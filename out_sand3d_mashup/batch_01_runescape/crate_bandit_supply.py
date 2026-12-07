"""Wilderness Bandit Camp open supply crate with lid ajar (780x660x640mm)."""
import sand3d as s3d

PANEL_MAT = ('bark', '#5C432B')
FRAME_MAT = ('oak', '#745232')
TRIM_MAT = ('steel', '#3D4046')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 780, 74, 48), y=sy * 266, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    box_raw = s3d.at(s3d.box("open_crate_raw", 780, 660, 592), z=48)
    cavity = s3d.at(s3d.box("crate_cavity", 690, 570, 530), z=110)
    parts.append(s3d.material(s3d.cut(box_raw, cavity), *PANEL_MAT))
    for i, (gx, gy) in enumerate(((-160, -90), (0, 60), (160, -60), (-70, 90), (110, 80))):
        item = s3d.at(s3d.chamfer(s3d.box("crate_good_%d" % i, 150, 110, 140), 22), x=gx, y=gy, z=480, rz=i * 19)
        parts.append(s3d.material(item, *TRIM_MAT))
    lid = s3d.at(s3d.box("ajar_lid", 790, 670, 36), x=110, z=652, rz=18)
    parts.append(s3d.material(lid, *FRAME_MAT))
    return s3d.assembly("crate_bandit_supply", *parts)
