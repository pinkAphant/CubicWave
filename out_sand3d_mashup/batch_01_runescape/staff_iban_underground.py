"""Iban's Staff with dark hooked claw headpiece and crimson eye (380x380x1920mm)."""
import sand3d as s3d

SHAFT_MAT = ('steel', '#28262C')
GEM_MAT = ('light', '#FF2E3B')
TRIM_MAT = ('steel', '#45424A')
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
        hook = s3d.at(s3d.torus("iban_hook", 240, 38), x=30, z=1720, rx=90)
        cut_h = s3d.at(s3d.box("hook_cut", 180, 120, 180), x=110, z=1580)
        eye = s3d.at(s3d.sphere("iban_eye", 110), x=20, z=1670)
        parts.extend([s3d.material(s3d.cut(hook, cut_h), *TRIM_MAT), s3d.material(eye, *GEM_MAT)])
    return s3d.assembly("staff_iban_underground", *parts)
