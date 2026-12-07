"""Air Rune Altar with concentric wind rings and levitating crystal (1280x1280x1680mm)."""
import sand3d as s3d

BASE_MAT = ('rock', '#8A929A')
SEC_MAT = ('marble', '#D9E2EC')
GLOW_MAT = ('light', '#C8F0FF')
TRIM_MAT = ('brass', '#C9A54A')


def build():
    parts = []
    # Stepped altar plinth seated at z=0
    step1 = s3d.chamfer(s3d.box("plinth_step_1", 1280, 1280, 180), 18)
    parts.append(s3d.material(step1, *BASE_MAT))
    step2 = s3d.at(s3d.chamfer(s3d.box("plinth_step_2", 1049, 1049, 160), 14), z=180)
    parts.append(s3d.material(step2, *BASE_MAT))
    ped = s3d.at(s3d.box("altar_pedestal", 716, 716, 520), z=340)
    parts.append(s3d.material(ped, *BASE_MAT))
    slab_raw = s3d.at(s3d.chamfer(s3d.box("altar_slab_raw", 870, 819, 140), 16), z=860)
    recess = s3d.at(s3d.box("rune_recess", 460, 435, 45), z=960)
    slab = s3d.cut(slab_raw, recess)
    parts.append(s3d.material(slab, *SEC_MAT))
    rune_inlay = s3d.at(s3d.box("rune_glow_inlay", 409, 384, 24), z=962)
    parts.append(s3d.material(rune_inlay, *GLOW_MAT))
    with s3d.facets(20):
        parts.append(s3d.material(s3d.at(s3d.torus("wind_ring_1", 520, 32), z=1220, rx=22), *TRIM_MAT))
        parts.append(s3d.material(s3d.at(s3d.torus("wind_ring_2", 380, 26), z=1340, ry=-26), *SEC_MAT))
        parts.append(s3d.material(s3d.at(s3d.cone("air_crystal_top", 180, 260, 0), z=1420), *GLOW_MAT))
        parts.append(s3d.material(s3d.at(s3d.cone("air_crystal_bot", 180, 200, 0), z=1420, rx=180), *GLOW_MAT))
    return s3d.assembly("rune_altar_air", *parts)
