"""Chaos Rune Altar with jagged cracked monoliths and crimson core (1380x1320x1760mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#382F35')
SEC_MAT = ('rock', '#573B42')
GLOW_MAT = ('light', '#FF3344')
TRIM_MAT = ('steel', '#2E2B30')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1380, 1320, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1131, 1082, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 772, 739, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 938, 844, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 496, 448, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 441, 396, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    for i, (px, py, ph, rx, ry) in enumerate(((-360, -240, 840, 8, -10), (360, -220, 920, -6, 12), (-320, 280, 1100, -10, -8), (340, 260, 1020, 10, 8))):
        sp = s3d.at(s3d.cone("chaos_spike_%d" % i, 190, ph, 18), x=px, y=py, z=340, rx=rx, ry=ry)
        parts.append(s3d.material(sp, *SEC_MAT))
    core = s3d.at(s3d.sphere("chaos_core", 240), z=1180)
    ring = s3d.at(s3d.torus("chaos_ring", 420, 30), z=1280, rx=38, ry=22)
    parts.extend([s3d.material(core, *GLOW_MAT), s3d.material(ring, *TRIM_MAT)])
    return s3d.assembly("rune_altar_chaos", *parts)
