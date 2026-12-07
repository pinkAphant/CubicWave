"""Shilo Village volcanic basalt smelter with wide lava trough (1460x1400x1960mm)."""
import sand3d as s3d

BODY_MAT = ('rock', '#383436')
BASE_MAT = ('rock', '#52423D')
FIRE_MAT = ('light', '#FF3D14')
TRIM_MAT = ('steel', '#2A282B')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1460, 1400, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 905, 260, 70), y=-760, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    body_raw = s3d.at(s3d.chamfer(s3d.box("smelter_body", 1284, 1176, 960), 24), z=260)
    mouth = s3d.at(s3d.box("smelter_mouth", 620, 480, 460), y=-476, z=320)
    parts.append(s3d.material(s3d.cut(body_raw, mouth), *BODY_MAT))
    with s3d.facets(16):
        for i, sx in enumerate((-1, 1)):
            flue = s3d.at(s3d.tube("twin_flue_%d" % i, 280, 190, 960), x=sx * 320, y=80, z=1220)
            collar = s3d.at(s3d.cylinder("flue_collar_%d" % i, 330, 60), x=sx * 320, y=80, z=2120)
            parts.extend([s3d.material(flue, *BASE_MAT), s3d.material(collar, *TRIM_MAT)])
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_shilo_volcanic", *parts)
