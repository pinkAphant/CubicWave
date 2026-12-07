"""Edgeville fortified stone furnace with side bellows stand (1520x1380x2080mm)."""
import sand3d as s3d

BODY_MAT = ('rock', '#5F636B')
BASE_MAT = ('rock', '#464950')
FIRE_MAT = ('light', '#FF601C')
TRIM_MAT = ('oak', '#6B492A')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1520, 1380, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 942, 260, 70), y=-750, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    body_raw = s3d.at(s3d.chamfer(s3d.box("furnace_core", 1124, 1131, 960), 22), x=-120, z=260)
    mouth = s3d.at(s3d.box("hearth_cut", 460, 420, 440), x=-120, y=-469, z=320)
    parts.append(s3d.material(s3d.cut(body_raw, mouth), *BODY_MAT))
    stack = s3d.at(s3d.box("furnace_stack", 380, 380, 860), x=-120, z=1220)
    parts.append(s3d.material(stack, *BASE_MAT))
    # Side bellows assembly
    b_stand = s3d.at(s3d.box("bellows_stand", 320, 360, 420), x=540, z=260)
    b_top = s3d.at(s3d.wedge("bellows_paddle", 380, 320, 180), x=520, z=680, rz=90)
    nozzle = s3d.at(s3d.cylinder("bellows_nozzle", 64, 240), x=320, z=660, ry=90)
    parts.extend([s3d.material(b_stand, *TRIM_MAT), s3d.material(b_top, *TRIM_MAT), s3d.material(nozzle, *BASE_MAT)])
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_edgeville_stone", *parts)
