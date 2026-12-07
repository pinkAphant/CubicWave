"""Law Rune Altar with white marble portico and balanced scale crown (1460x1220x1880mm)."""
import sand3d as s3d

BASE_MAT = ('marble', '#E4E6EA')
SEC_MAT = ('marble', '#BFC6D0')
GLOW_MAT = ('light', '#5A8DFF')
TRIM_MAT = ('brass', '#D9B44A')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1460, 1220, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1197, 1000, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 817, 683, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 992, 780, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 525, 414, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 467, 366, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(16):
        for i, sx in enumerate((-1, 1)):
            col = s3d.at(s3d.cylinder("law_col_%d" % i, 140, 1280), x=sx * 480, y=240, z=340)
            parts.append(s3d.material(col, *BASE_MAT))
    lintel = s3d.at(s3d.chamfer(s3d.box("law_lintel", 1180, 260, 140), 16), y=240, z=1620)
    pediment = s3d.at(s3d.wedge("law_pediment", 1140, 240, 140), y=240, z=1760)
    beam = s3d.at(s3d.box("law_scale_beam", 420, 28, 28), z=1280)
    parts.extend([s3d.material(lintel, *SEC_MAT), s3d.material(pediment, *BASE_MAT), s3d.material(beam, *TRIM_MAT)])
    for i, sx in enumerate((-1, 1)):
        pan = s3d.at(s3d.cone("law_scale_pan_%d" % i, 130, 50, 40), x=sx * 190, z=1120)
        parts.append(s3d.material(pan, *GLOW_MAT))
    return s3d.assembly("rune_altar_law", *parts)
