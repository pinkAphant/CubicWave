"""Staff of Fire with blazing ruby flame orb and blackened collar (360x360x1900mm)."""
import sand3d as s3d

SHAFT_MAT = ('walnut', '#543222')
GEM_MAT = ('light', '#FF541C')
TRIM_MAT = ('steel', '#32343A')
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
        orb = s3d.at(s3d.sphere("fire_orb", 146), z=1630)
        flame = s3d.at(s3d.cone("fire_tip", 110, 160, 0), z=1740)
        parts.extend([s3d.material(orb, *GEM_MAT), s3d.material(flame, *GEM_MAT)])
        for i in range(4):
            sp = s3d.at(s3d.cone("crown_spike_%d" % i, 34, 170, 8), x=0, y=72, z=1590, rx=-22, rz=i * 90)
            parts.append(s3d.material(sp, *TRIM_MAT))
    return s3d.assembly("staff_of_fire", *parts)
