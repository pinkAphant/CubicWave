"""Earth Rune Altar with mossy megalith blocks and stone rune plinth (1480x1320x1580mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#6D6254')
SEC_MAT = ('moss', '#4E703C')
GLOW_MAT = ('light', '#8CD452')
TRIM_MAT = ('bark', '#5C442E')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1480, 1320, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1213, 1082, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 828, 739, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 1006, 844, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 532, 448, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 473, 396, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    for i, (px, py, ph, rz) in enumerate(((-420, 220, 960, 12), (430, 190, 880, -15), (0, 340, 1140, 4))):
        blk = s3d.at(s3d.chamfer(s3d.box("earth_megalith_%d" % i, 240, 180, ph), 22), x=px, y=py, z=340, rz=rz)
        parts.append(s3d.material(blk, *BASE_MAT))
        moss = s3d.at(s3d.box("earth_moss_%d" % i, 220, 160, 45), x=px, y=py, z=340 + ph, rz=rz)
        parts.append(s3d.material(moss, *SEC_MAT))
    shard = s3d.at(s3d.cone("earth_rune_shard", 200, 360, 40), z=1000)
    parts.append(s3d.material(shard, *GLOW_MAT))
    return s3d.assembly("rune_altar_earth", *parts)
