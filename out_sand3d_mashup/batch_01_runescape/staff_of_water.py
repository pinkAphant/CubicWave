"""Staff of Water with sapphire aqua orb and silver wave rings (340x340x1880mm)."""
import sand3d as s3d

SHAFT_MAT = ('oak', '#6B4E34')
GEM_MAT = ('light', '#3BC8FF')
TRIM_MAT = ('brushed_steel', '#A4B2C2')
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
        orb = s3d.at(s3d.sphere("water_orb", 150), z=1640)
        r1 = s3d.at(s3d.torus("orb_ring_1", 230, 22), z=1715, rx=65)
        r2 = s3d.at(s3d.torus("orb_ring_2", 230, 22), z=1715, ry=65)
        parts.extend([s3d.material(orb, *GEM_MAT), s3d.material(r1, *TRIM_MAT), s3d.material(r2, *TRIM_MAT)])
    return s3d.assembly("staff_of_water", *parts)
