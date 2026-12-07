"""Al Kharid sandstone smelting kiln with desert wind cowl (1420x1340x2060mm)."""
import sand3d as s3d

BODY_MAT = ('sand', '#C8A978')
BASE_MAT = ('rock', '#9C835C')
FIRE_MAT = ('light', '#FF7E26')
TRIM_MAT = ('copper', '#A86238')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1420, 1340, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 880, 260, 70), y=-730, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    lower_raw = s3d.at(s3d.chamfer(s3d.box("kiln_lower", 1192, 1125, 760), 20), z=260)
    mouth = s3d.at(s3d.box("kiln_mouth", 480, 440, 440), y=-455, z=320)
    lower = s3d.cut(lower_raw, mouth)
    mid = s3d.at(s3d.chamfer(s3d.box("kiln_mid", 908, 857, 460), 18), z=1020)
    stack = s3d.at(s3d.box("kiln_stack", 420, 420, 580), z=1480)
    parts.extend([s3d.material(lower, *BODY_MAT), s3d.material(mid, *BODY_MAT), s3d.material(stack, *BASE_MAT)])
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_alkharid_sandstone", *parts)
