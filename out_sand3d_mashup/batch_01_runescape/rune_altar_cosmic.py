"""Cosmic Rune Altar with starry triad columns and orbiting halo torus (1400x1400x1840mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#333952')
SEC_MAT = ('marble', '#A8B0D4')
GLOW_MAT = ('light', '#FFE169')
TRIM_MAT = ('brass', '#D6B24C')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1400, 1400, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1148, 1148, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 784, 784, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 952, 896, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 504, 476, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 448, 420, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(16):
        for i, ang in enumerate((0, 120, 240)):
            col = s3d.at(s3d.cylinder("cosmic_col_%d" % i, 120, 1260), x=0, y=460, z=180, rz=ang)
            parts.append(s3d.material(col, *SEC_MAT))
        halo = s3d.at(s3d.torus("cosmic_halo", 680, 42), z=1460)
        star = s3d.at(s3d.sphere("cosmic_star", 220), z=1400)
        parts.extend([s3d.material(halo, *TRIM_MAT), s3d.material(star, *GLOW_MAT)])
    return s3d.assembly("rune_altar_cosmic", *parts)
