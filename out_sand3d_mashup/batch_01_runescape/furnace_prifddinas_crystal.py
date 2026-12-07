"""Prifddinas elven crystal-core singing furnace (1320x1320x2100mm)."""
import sand3d as s3d

BODY_MAT = ('marble', '#DCE3EB')
BASE_MAT = ('glass', '#9EDBFF')
FIRE_MAT = ('light', '#5CE1FF')
TRIM_MAT = ('brass', '#D8BE6A')


def build():
    parts = []
    plinth = s3d.chamfer(s3d.box("furnace_plinth", 1320, 1320, 260), 18)
    parts.append(s3d.material(plinth, *BASE_MAT))
    hearth_shelf = s3d.at(s3d.box("hearth_shelf", 818, 260, 70), y=-720, z=260)
    parts.append(s3d.material(hearth_shelf, *BASE_MAT))
    with s3d.facets(8):
        shell_raw = s3d.at(s3d.cylinder("crystal_shell", 1108, 1040), z=260)
        mouth = s3d.at(s3d.box("crystal_mouth", 440, 460, 480), y=-475, z=320)
        parts.append(s3d.material(s3d.cut(shell_raw, mouth), *BODY_MAT))
        spire = s3d.at(s3d.cone("crystal_spire", 980, 780, 120), z=1300)
        parts.append(s3d.material(spire, *BASE_MAT))
        ring = s3d.at(s3d.torus("crystal_halo", 560, 34), z=1620)
        parts.append(s3d.material(ring, *TRIM_MAT))
    # Glowing coal bed and smelting flames inside hearth
    embers = s3d.at(s3d.box("ember_bed", 420, 340, 90), y=-220, z=320)
    parts.append(s3d.material(embers, *FIRE_MAT))
    for i, fx in enumerate((-110, 0, 110)):
        fl = s3d.at(s3d.cone("hearth_flame_%d" % i, 90, 220 + (i % 2) * 60, 0), x=fx, y=-240, z=400)
        parts.append(s3d.material(fl, *FIRE_MAT))
    return s3d.assembly("furnace_prifddinas_crystal", *parts)
