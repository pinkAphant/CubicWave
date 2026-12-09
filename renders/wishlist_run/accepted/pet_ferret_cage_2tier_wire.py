"""Tall rolling two-tier steel ferret/chinchilla cage with hammock and ramps."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
TRAY = ("plastic", "#38B6FF")
HAMMOCK = ("fabric", "#FF5983")


def build():
    parts = []
    # 4 caster wheels at z=0..60
    with s3d.facets(8):
        for wx in (-340, 340):
            for wy in (-210, 210):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 60, 36), *STEEL), x=wx, y=wy, z=0))

    # Lower steel frame rails (z=60..460)
    parts.append(s3d.at(s3d.material(s3d.box("lower_base", 780, 520, 24), *STEEL), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("lower_tray", 740, 480, 20), *TRAY), z=84))
    for px in (-370, 370):
        for py in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 24, 24, 1160), *STEEL), x=px, y=py, z=84))

    # Mid shelf tray (z=560)
    parts.append(s3d.at(s3d.material(s3d.box("mid_shelf", 760, 500, 20), *TRAY), z=560))

    # Upper enclosure wire bars (z=580..1220)
    parts.append(s3d.at(s3d.material(s3d.box("upper_floor", 760, 500, 20), *TRAY), z=580))
    parts.append(s3d.at(s3d.material(s3d.box("upper_top", 780, 520, 20), *STEEL), z=1220))
    for bx in range(-300, 301, 100):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_f_{bx}", 12, 12, 620), *STEEL), x=bx, y=-250, z=600))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_b_{bx}", 12, 12, 620), *STEEL), x=bx, y=250, z=600))
    for by in range(-180, 181, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_l_{by}", 12, 12, 620), *STEEL), x=-380, y=by, z=600))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_r_{by}", 12, 12, 620), *STEEL), x=380, y=by, z=600))

    # Hanging fabric hammock on lower tier
    parts.append(s3d.at(s3d.material(s3d.box("hammock", 320, 220, 24), *HAMMOCK), x=120, y=40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("hammock_strap_l", 16, 16, 220), *STEEL), x=-20, y=40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("hammock_strap_r", 16, 16, 220), *STEEL), x=260, y=40, z=240))

    # Lower ramp connecting lower tray to mid shelf
    parts.append(s3d.at(s3d.material(s3d.box("lower_ramp", 140, 240, 20), *TRAY), x=-220, y=-80, z=320, ry=-24))

    return s3d.assembly("pet_ferret_cage_2tier_wire", *parts)
