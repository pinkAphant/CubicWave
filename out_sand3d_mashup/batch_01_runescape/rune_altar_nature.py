"""Nature Rune Altar with living root cradle and emerald rune stone (1360x1360x1660mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#5F6658')
SEC_MAT = ('bark', '#5E432B')
GLOW_MAT = ('light', '#3EE67A')
TRIM_MAT = ('moss', '#487A40')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1360, 1360, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1115, 1115, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 761, 761, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 924, 870, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 489, 462, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 435, 408, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    for i in range(4):
        root = s3d.at(s3d.cone("nature_root_%d" % i, 160, 880, 50), x=0, y=380, z=180, rx=-18, rz=i * 90 + 45)
        parts.append(s3d.material(root, *SEC_MAT))
    with s3d.facets(12):
        gem = s3d.at(s3d.cone("nature_gem_top", 210, 300, 0), z=1260)
        gem_b = s3d.at(s3d.cone("nature_gem_bot", 210, 180, 0), z=1260, rx=180)
        parts.extend([s3d.material(gem, *GLOW_MAT), s3d.material(gem_b, *GLOW_MAT)])
    return s3d.assembly("rune_altar_nature", *parts)
