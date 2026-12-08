"""Leaping antlered stag alebrije with spiral-carved golden antlers and butterfly wings."""
import sand3d as s3d

COBALT = ("painted_metal", "#1F6FEB")
GOLD = ("painted_metal", "#F5B822")
CRIMSON = ("painted_metal", "#D42626")
EYE = ("glossy_plastic", "#14161A")


def build():
    parts = []
    # Four tucked leaping legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-48, -140), (48, -140), (-48, 120), (48, 120))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leap_leg_{i}", 44, 160), *COBALT), x=lx, y=ly, z=0))

    # Streamlined cobalt body & arched neck
    parts.append(s3d.at(s3d.material(s3d.box("stag_body", 150, 340, 150), *COBALT), y=10, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("stag_neck", 96, 110, 180), *COBALT), y=-150, z=240, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("stag_head", 92, 130, 86), *COBALT), y=-225, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("stag_muzzle", 56, 70, 48), *GOLD), y=-310, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("stag_eye_l", 14, 18, 18), *EYE), x=-34, y=-270, z=430))
    parts.append(s3d.at(s3d.material(s3d.box("stag_eye_r", 14, 18, 18), *EYE), x=34, y=-270, z=430))
    parts.append(s3d.at(s3d.material(s3d.wedge("stag_tail", 48, 110, 48), *GOLD), y=190, z=240, rx=25))

    # Golden butterfly wings rising to z=740
    for side, sx in (("l", -1), ("r", 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_lower_{side}", 115, 180, 24), *GOLD), x=sx * 125, y=20, z=260, ry=sx * 28))
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_upper_{side}", 115, 150, 24), *CRIMSON), x=sx * 132, y=40, z=420, ry=sx * 38))

    # Spiral-carved golden antlers reaching z=740
    with s3d.facets(6):
        for side, sx in (("l", -1), ("r", 1)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"antler_main_{side}", 24, 260), *GOLD), x=sx * 36, y=-190, z=450, ry=sx * 22))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"antler_tine_{side}", 20, 110), *GOLD), x=sx * 110, y=-190, z=630, ry=sx * 45))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"antler_brow_{side}", 20, 90), *GOLD), x=sx * 46, y=-240, z=440, ry=sx * 60))

    return s3d.assembly("wf_ddlm_alebrije_antlered_stag", *parts)
