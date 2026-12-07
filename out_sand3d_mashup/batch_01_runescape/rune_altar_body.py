"""Body Rune Altar with octagonal stepped dais and central sigil disk (1340x1340x1540mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#787470')
SEC_MAT = ('marble', '#C7BEB4')
GLOW_MAT = ('light', '#6FA8FF')
TRIM_MAT = ('steel', '#525862')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1340, 1340, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1098, 1098, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 750, 750, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 911, 857, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 482, 455, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 428, 402, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(8):
        dais = s3d.at(s3d.cylinder("body_oct_dais", 820, 120), z=1000)
        parts.append(s3d.material(dais, *SEC_MAT))
        sigil = s3d.at(s3d.cylinder("body_sigil_disc", 440, 50), z=1120)
        parts.append(s3d.material(sigil, *GLOW_MAT))
        for i in range(4):
            fin = s3d.at(s3d.box("body_fin_%d" % i, 90, 140, 380), x=0, y=310, z=1120, rz=i * 90)
            parts.append(s3d.material(fin, *TRIM_MAT))
    return s3d.assembly("rune_altar_body", *parts)
