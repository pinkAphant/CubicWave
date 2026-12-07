"""Fire Rune Altar with four corner ember braziers and basalt table (1440x1440x1720mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#3A3232')
SEC_MAT = ('rock', '#543B34')
GLOW_MAT = ('light', '#FF5A1F')
TRIM_MAT = ('copper', '#B35A32')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1440, 1440, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1180, 1180, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 806, 806, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 979, 921, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 518, 489, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 460, 432, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(16):
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            post = s3d.at(s3d.cylinder("brazier_post_%d" % i, 90, 980), x=sx * 500, y=sy * 500, z=180)
            bowl = s3d.at(s3d.cone("brazier_bowl_%d" % i, 120, 140, 220), x=sx * 500, y=sy * 500, z=1160)
            flame = s3d.at(s3d.cone("brazier_flame_%d" % i, 150, 260, 0), x=sx * 500, y=sy * 500, z=1300)
            parts.extend([s3d.material(post, *TRIM_MAT), s3d.material(bowl, *TRIM_MAT), s3d.material(flame, *GLOW_MAT)])
        core = s3d.at(s3d.cone("fire_core_spire", 220, 420, 0), z=1020)
        parts.append(s3d.material(core, *GLOW_MAT))
    return s3d.assembly("rune_altar_fire", *parts)
