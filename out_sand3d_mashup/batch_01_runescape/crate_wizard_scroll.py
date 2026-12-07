"""Wizards Tower tall scroll-archive crate with brass clasps (720x720x860mm)."""
import sand3d as s3d

PANEL_MAT = ('walnut', '#593A23')
FRAME_MAT = ('brass', '#D6AF4A')
TRIM_MAT = ('fabric', '#EDE3CC')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 720, 74, 48), y=sy * 296, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    box_raw = s3d.at(s3d.box("open_crate_raw", 720, 720, 812), z=48)
    cavity = s3d.at(s3d.box("crate_cavity", 630, 630, 750), z=110)
    parts.append(s3d.material(s3d.cut(box_raw, cavity), *PANEL_MAT))
    for i, (gx, gy) in enumerate(((-160, -90), (0, 60), (160, -60), (-70, 90), (110, 80))):
        item = s3d.at(s3d.chamfer(s3d.box("crate_good_%d" % i, 150, 110, 140), 22), x=gx, y=gy, z=700, rz=i * 19)
        parts.append(s3d.material(item, *TRIM_MAT))
    return s3d.assembly("crate_wizard_scroll", *parts)
