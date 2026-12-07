"""Zamorak God Staff with twin crimson trident horns (380x380x1940mm)."""
import sand3d as s3d

SHAFT_MAT = ('steel', '#2E292C')
GEM_MAT = ('light', '#FF3344')
TRIM_MAT = ('brass', '#C99A3E')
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
        cross = s3d.at(s3d.box("trident_cross", 260, 44, 44), z=1600)
        mid_p = s3d.at(s3d.cone("trident_mid", 56, 300, 8), z=1630)
        parts.extend([s3d.material(cross, *TRIM_MAT), s3d.material(mid_p, *GEM_MAT)])
        for i, sx in enumerate((-1, 1)):
            side_p = s3d.at(s3d.cone("trident_side_%d" % i, 44, 260, 8), x=sx * 115, z=1620, ry=sx * 12)
            parts.append(s3d.material(side_p, *TRIM_MAT))
    return s3d.assembly("staff_zamorak_god", *parts)
