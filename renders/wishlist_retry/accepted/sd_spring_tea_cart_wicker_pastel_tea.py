"""Pastel wicker two-tier rolling spring tea trolley (860x520x880mm)."""
import sand3d as s3d

OAK = ("oak", "#C8A068")
METAL = ("painted_metal", "#F4F0EA")
MINT = ("ceramic", "#A8E4CC")
PINK = ("ceramic", "#F2B8C8")


def build():
    parts = []
    with s3d.facets(10):
        for i, (wx, wy) in enumerate(((-360, -220), (-360, 220), (360, -220), (360, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 120, 28), *METAL), x=wx, y=wy, z=60, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 24, 120), *OAK), x=wx, y=wy, z=110))
    for i, (px, py) in enumerate(((-390, -220), (-390, 220), (390, -220), (390, 220))):
        parts.append(s3d.at(s3d.material(s3d.box(f"cart_post_{i}", 28, 28, 740), *OAK), x=px, y=py, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("wicker_lower_tier", 800, 460, 24), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("wicker_upper_tier", 800, 460, 24), *OAK), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 28, 460, 28), *OAK), x=-416, z=852))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("floral_teapot", 160), *MINT), x=-120, z=584))
        parts.append(s3d.at(s3d.material(s3d.cylinder("teapot_lid", 90, 36), *PINK), x=-120, z=724))
        for i, cx in enumerate((120, 220, 320)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"teacup_{i}", 70, 60), *MINT), x=cx, y=-80, z=584))
    return s3d.assembly("sd_spring_tea_cart_wicker_pastel_tea", *parts)
