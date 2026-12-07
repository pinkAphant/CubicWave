"""Guthix God Staff with balanced emerald druid crescent (360x360x1900mm)."""
import sand3d as s3d

SHAFT_MAT = ('oak', '#6E4D2E')
GEM_MAT = ('light', '#3EE674')
TRIM_MAT = ('brass', '#C9A54A')
STAND_MAT = ("rock", "#5C6068")


def build():
    parts = []
    with s3d.facets(18):
        # Carved arcane staff stand seated at z=0
        s_base = s3d.cone("staff_stand_base", 320, 74, 220)
        s_cup = s3d.at(s3d.tube("staff_stand_cup", 110, 64, 140), z=74)
        parts.extend([s3d.material(s_base, *STAND_MAT), s3d.material(s_cup, *TRIM_MAT)])
        # Main tapered staff shaft + grip bands
        shaft = s3d.at(s3d.cone("staff_shaft", 44, 1520, 56), z=50)
        grip = s3d.at(s3d.cylinder("staff_grip", 56, 260), z=780)
        collar = s3d.at(s3d.cone("staff_collar", 64, 80, 96), z=1520)
        parts.extend([s3d.material(shaft, *SHAFT_MAT), s3d.material(grip, *TRIM_MAT), s3d.material(collar, *TRIM_MAT)])
        cres_raw = s3d.at(s3d.torus("staff_crescent", 220, 32), z=1710, rx=90)
        cut_t = s3d.at(s3d.box("cres_cut", 260, 120, 140), z=1780)
        orb = s3d.at(s3d.sphere("elemental_orb", 148), z=1640)
        parts.extend([s3d.material(s3d.cut(cres_raw, cut_t), *TRIM_MAT), s3d.material(orb, *GEM_MAT)])
    return s3d.assembly("staff_guthix_god", *parts)
