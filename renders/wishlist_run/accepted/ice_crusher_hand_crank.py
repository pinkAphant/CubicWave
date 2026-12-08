"""Vintage chrome and red hand-crank ice crusher seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
RED = ("painted_metal", "#C43228")
GLASS = ("glass", "#D8EEF4")


def build():
    parts = []
    # Heavy cast base plate (140 x 130 x 16 at z=0)
    base = s3d.at(s3d.material(s3d.box("crusher_base", 140, 130, 16), *CHROME), z=0)
    parts.append(base)

    # Rear vertical support column (z=16..220)
    col = s3d.at(s3d.material(s3d.box("crusher_column", 44, 44, 204), *CHROME), x=0, y=42, z=16)
    parts.append(col)

    # Overhanging top hopper housing (z=220..240)
    hopper = s3d.at(s3d.material(s3d.box("crusher_hopper", 110, 110, 20), *RED), x=0, y=10, z=220)
    parts.append(hopper)

    # Clear glass catch cup seated on base (z=16..116)
    with s3d.facets(12):
        cup = s3d.at(s3d.material(s3d.cylinder("catch_cup", 84, 100), *GLASS), x=0, y=-18, z=16)
        parts.append(cup)

    # Side crank arm + red knob on +X side (total X width = 148 mm)
    with s3d.facets(8):
        crank_shaft = s3d.at(
            s3d.material(s3d.cylinder("crank_shaft", 16, 24), *CHROME),
            x=55, y=42, z=160, ry=90,
        )
        crank_arm = s3d.at(
            s3d.material(s3d.box("crank_arm", 12, 16, 64), *CHROME),
            x=73, y=42, z=160,
        )
        crank_knob = s3d.at(
            s3d.material(s3d.cylinder("crank_knob", 24, 28), *RED),
            x=62, y=42, z=212, ry=90,
        )
        parts.extend([crank_shaft, crank_arm, crank_knob])

    return s3d.assembly("ice_crusher_hand_crank", *parts)
