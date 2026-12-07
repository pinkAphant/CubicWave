"""Staff of Earth with mossy basalt core and bronze leaf prongs (360x360x1840mm)."""
import sand3d as s3d

SHAFT_MAT = ('bark', '#5A402A')
GEM_MAT = ('light', '#7AE048')
TRIM_MAT = ('copper', '#A66538')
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
        gem = s3d.at(s3d.cone("earth_gem_top", 120, 180, 0), z=1660)
        parts.append(s3d.material(gem, *GEM_MAT))
        for i, ang in enumerate((0, 120, 240)):
            pr = s3d.at(s3d.cone("earth_prong_%d" % i, 36, 220, 10), x=0, y=62, z=1580, rx=-14, rz=ang)
            parts.append(s3d.material(pr, *TRIM_MAT))
    return s3d.assembly("staff_of_earth", *parts)
