"""Full repair station with perforated steel pegboard and overhead tool bar 1600x780x1680 mm."""
import sand3d as s3d

WOOD = ("birch", "#B89364")
FRAME = ("steel", "#3A3F45")
PEG = ("painted_metal", "#525C64")
VISE = ("painted_metal", "#9E342A")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    for sx in (-735, 735):
        for sy in (-325, 325):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 840), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1490, 670, 34), *WOOD), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 780, 56), *WOOD), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 120), *VISE), x=-640, y=-300, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 56, 130), *VISE), x=-640, y=-430, z=906))
    parts.append(s3d.at(s3d.material(s3d.box("peg_post_l", 44, 44, 784), *FRAME), x=-760, y=360, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("peg_post_r", 44, 44, 784), *FRAME), x=760, y=360, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1540, 28, 704), *PEG), y=364, z=956))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 32, 260, 32), *FRAME), y=240, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_bar", 540, 80, 44), *LAMP), y=130, z=1580))
    return s3d.assembly("repair_pegboard_station", *parts)
