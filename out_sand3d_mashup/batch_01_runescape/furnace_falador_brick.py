"""Falador red-brick smithing furnace with iron hearth grate (1480x1320x2140mm)."""
import sand3d as s3d

BODY_MAT = ('ceramic', '#8E4335')
BASE_MAT = ('rock', '#6D6E72')
FIRE_MAT = ('light', '#FF5514')
TRIM_MAT = ('steel', '#2E3136')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1480, 1320, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 917, 260, 70), y=-720, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    box_raw = s3d.at(s3d.box("furnace_chamber", 1272, 1108, 860), z=260)
    mouth = s3d.at(s3d.box("hearth_cut", 540, 460, 480), y=-448, z=320)
    chamber = s3d.cut(box_raw, mouth)
    hood = s3d.at(s3d.cone("furnace_hood", 1361, 480, 380), z=1120)
    chimney = s3d.at(s3d.box("chimney_shaft", 380, 380, 540), z=1600)
    parts.extend([s3d.material(chamber, *BODY_MAT), s3d.material(hood, *BASE_MAT), s3d.material(chimney, *BODY_MAT)])
    for i, gx in enumerate((-180, -60, 60, 180)):
        bar = s3d.at(s3d.box("grate_bar_%d" % i, 22, 22, 460), x=gx, y=-554, z=320)
        parts.append(s3d.material(bar, *TRIM_MAT))
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_falador_brick", *parts)
