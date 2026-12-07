"""Water Rune Altar with recessed basin pool and curved ripple arch (1420x1420x1620mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#556876')
SEC_MAT = ('water', '#2B88C9')
GLOW_MAT = ('light', '#56D4FF')
TRIM_MAT = ('moss', '#3D6B4A')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1420, 1420, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1164, 1164, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 795, 795, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 965, 908, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 511, 482, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 454, 426, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(24):
        rim = s3d.at(s3d.tube("water_basin_rim", 760, 620, 180), z=1000)
        pool = s3d.at(s3d.cylinder("water_pool", 610, 120), z=1005)
        parts.append(s3d.material(rim, *BASE_MAT))
        parts.append(s3d.material(pool, *SEC_MAT))
        arch = s3d.at(s3d.torus("water_arch", 680, 56), y=180, z=1280, rx=90)
        parts.append(s3d.material(arch, *BASE_MAT))
        drop = s3d.at(s3d.sphere("water_drop_core", 150), z=1240)
        parts.append(s3d.material(drop, *GLOW_MAT))
    return s3d.assembly("rune_altar_water", *parts)
