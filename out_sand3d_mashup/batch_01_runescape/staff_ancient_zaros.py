"""Ancient Staff with purple Zarosian sigil head and gold bands (360x360x1900mm)."""
import sand3d as s3d

SHAFT_MAT = ('rock', '#2E2A36')
GEM_MAT = ('light', '#B654FF')
TRIM_MAT = ('brass', '#DFB84C')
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
        ring = s3d.at(s3d.torus("zaros_ring", 230, 28), z=1730, rx=90)
        cross_v = s3d.at(s3d.box("zaros_v", 34, 34, 280), z=1590)
        cross_h = s3d.at(s3d.box("zaros_h", 240, 34, 34), z=1720)
        gem = s3d.at(s3d.sphere("zaros_gem", 96), z=1690)
        parts.extend([s3d.material(ring, *TRIM_MAT), s3d.material(cross_v, *TRIM_MAT), s3d.material(cross_h, *TRIM_MAT), s3d.material(gem, *GEM_MAT)])
    return s3d.assembly("staff_ancient_zaros", *parts)
