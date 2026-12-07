"""Armorer gunsmithing bench with dual barrel clamps and magazine rack 1680x800x1560 mm."""
import sand3d as s3d

TOP = ("walnut", "#6C4C34")
FRAME = ("steel", "#383D43")
VISE = ("painted_metal", "#96342C")
PEG = ("painted_metal", "#485058")


def build():
    parts = []
    for sx in (-770, 770):
        for sy in (-330, 330):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 74, 74, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1560, 680, 36), *TOP), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1680, 800, 60), *TOP), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("back_board", 1620, 36, 520), *TOP), y=370, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vise", 180, 220, 130), *VISE), x=-660, y=-320, z=900))
    return s3d.assembly("wb_gunsmith_vise", *parts)
