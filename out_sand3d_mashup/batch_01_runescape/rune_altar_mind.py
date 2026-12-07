"""Mind Rune Altar with twin psychic obelisk pillars and glowing slab (1360x1180x1740mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#6A6673')
SEC_MAT = ('rock', '#8B8498')
GLOW_MAT = ('light', '#F59E3F')
TRIM_MAT = ('steel', '#454A54')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1360, 1180, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1115, 967, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 761, 660, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 924, 755, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 489, 401, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 435, 354, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    for i, sx in enumerate((-1, 1)):
        col = s3d.at(s3d.box("mind_pillar_%d" % i, 180, 180, 1180), x=sx * 470, y=120, z=340)
        cap = s3d.at(s3d.cone("mind_cap_%d" % i, 240, 220, 0), x=sx * 470, y=120, z=1520)
        parts.append(s3d.material(col, *SEC_MAT))
        parts.append(s3d.material(cap, *TRIM_MAT))
    orb = s3d.at(s3d.sphere("mind_orb", 220), z=1180)
    parts.append(s3d.material(orb, *GLOW_MAT))
    return s3d.assembly("rune_altar_mind", *parts)
