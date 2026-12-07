"""Classic timber repair bench with cast-iron corner vise and lower shelf 1480x740x1020 mm."""
import sand3d as s3d

WOOD = ("oak", "#946A42")
IRON = ("steel", "#3B4046")
VISE = ("painted_metal", "#8C332B")
TOOL = ("brushed_steel", "#7E868E")


def build():
    parts = []
    for sx in (-675, 675):
        for sy in (-305, 305):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1370, 630, 34), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1480, 740, 56), *WOOD), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-580, y=-280, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-580, y=-410, z=906))
    return s3d.assembly("repair_timber_vise", *parts)
