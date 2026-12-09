"""Wooden festival display rack with draped silk hanbok jacket seated at z=0."""
import sand3d as s3d

WIDTH = 1100
DEPTH = 480
HEIGHT = 1650

PINE = ("pine", "#B88F58")
MAGENTA = ("fabric", "#E0287A")
TEAL = ("fabric", "#229C8B")
GOLD = ("fabric", "#E8C15A")


def build():
    parts = []
    # Wooden hanger stand seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_foot_{sx}", 120, 420, 36), *PINE), x=sx * 480, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_post_{sx}", 48, 48, 1614), *PINE), x=sx * 480, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("stand_crossbar", 1000, 44, 44), *PINE), z=1606))

    # Draped silk hanbok jacket
    parts.append(s3d.at(s3d.material(s3d.box("hanbok_body", 420, 120, 560), *MAGENTA), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("hanbok_skirt", 480, 140, 620), *TEAL), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("hanbok_collar", 160, 130, 120), *GOLD), z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("hanbok_sleeve_l", 220, 110, 140), *MAGENTA), x=-310, z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("hanbok_sleeve_r", 220, 110, 140), *MAGENTA), x=310, z=1280))

    return s3d.assembly("wf_korean_hanbok_kiosk_rack", *parts)
