"""Retro mechanical analog bathroom scale with textured vinyl mat and chrome dial bezel."""
import sand3d as s3d

VINYL = ("painted_metal", "#E8E4D8")
CHROME = ("chrome", "#D6DCE2")
DIAL_BG = ("ceramic", "#F4F2EC")
DIAL_INK = ("painted_metal", "#22252A")
RED = ("painted_metal", "#C9342C")


def build():
    parts = []
    # Textured vinyl base mat (285 x 295 x 24)
    mat = s3d.at(s3d.material(s3d.box("vinyl_mat", 285, 295, 24), *VINYL), z=0)
    parts.append(mat)

    # Chrome dial bezel + white ceramic dial face + red needle (top at z=58)
    with s3d.facets(12):
        bezel = s3d.at(s3d.material(s3d.cylinder("chrome_dial_bezel", 148, 16), *CHROME), y=45, z=24)
        dial_face = s3d.at(s3d.material(s3d.cylinder("dial_face", 126, 10), *DIAL_BG), y=45, z=38)
        parts.extend([bezel, dial_face])

    # Red weight indicator needle + center pivot pin
    needle = s3d.at(s3d.material(s3d.box("weight_needle", 8, 56, 6), *RED), y=28, z=46)
    parts.append(needle)
    with s3d.facets(6):
        pin = s3d.at(s3d.material(s3d.cylinder("needle_pivot", 16, 8), *DIAL_INK), y=45, z=48)
        parts.append(pin)

    return s3d.assembly("bath_scale_analog_dial", *parts)
