"""Vintage roadside GAS/MOTEL directional arrow sign on tall rusted steel pole (1480x260x2950 mm)."""
import sand3d as s3d

TEAL = ("painted_metal", "#38686C")
CREAM = ("painted_metal", "#D6CBB4")
RED = ("painted_metal", "#A83226")
POLE = ("steel", "#644432")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.material(s3d.cylinder("base", 260, 90), *POLE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 110, 2860), *POLE), z=0))
    # Main motel sign cabinet + lower directional arrow blade
    parts.append(s3d.at(s3d.material(s3d.box("motel_box", 1260, 145, 580), *TEAL), x=180, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("motel_face", 1140, 160, 460), *CREAM), x=180, z=2340))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_blade", 1120, 48, 220), *RED), x=240, z=1960))
    parts.append(s3d.at(s3d.material(s3d.wedge("arrow_tip", 240, 48, 320, top=10), *RED), x=910, z=1910, ry=90))
    asm = s3d.assembly("highway_sign_motel_arrow", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
