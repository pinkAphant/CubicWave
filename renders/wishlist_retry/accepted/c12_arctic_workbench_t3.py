"""Frost white and ice blue tier-3 industrial workbench with vise, pegboard, and lamp."""
import sand3d as s3d

BENCH = ("painted_metal", "#DCE4EC")
FRAME = ("steel", "#3F4B59")
ICE = ("painted_metal", "#5FA8D3")
VISE = ("brushed_steel", "#AEB9C2")
LAMP = ("light", "#FFE49A")


def build():
    parts = []
    for x in (-730, 730):
        for y in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{x}_{y}", 60, 60, 820), *FRAME), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1460, 440, 32), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1600, 560, 56), *BENCH), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("back_pegboard", 1520, 32, 680), *ICE), y=264, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 160, 120), *VISE), x=-580, y=-140, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 40, 120), *VISE), x=-580, y=-240, z=876))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 220), *FRAME), x=480, y=180, z=876))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 180, 100, d2=40), *LAMP), x=480, y=180, z=1096))
    return s3d.assembly("c12_arctic_workbench_t3", *parts)
