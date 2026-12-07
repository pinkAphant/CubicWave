"""Saradomin God Staff with radiant star-halo sapphire crown (360x360x1940mm)."""
import sand3d as s3d

SHAFT_MAT = ('marble', '#E0E4EC')
GEM_MAT = ('light', '#5A9BFF')
TRIM_MAT = ('brass', '#E6C252')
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
        halo = s3d.at(s3d.torus("sara_halo", 240, 24), z=1740, rx=90)
        v_ray = s3d.at(s3d.box("sara_v", 36, 36, 320), z=1580)
        h_ray = s3d.at(s3d.box("sara_h", 280, 36, 36), z=1720)
        gem = s3d.at(s3d.sphere("sara_gem", 110), z=1685)
        parts.extend([s3d.material(halo, *TRIM_MAT), s3d.material(v_ray, *TRIM_MAT), s3d.material(h_ray, *TRIM_MAT), s3d.material(gem, *GEM_MAT)])
    return s3d.assembly("staff_saradomin_god", *parts)
