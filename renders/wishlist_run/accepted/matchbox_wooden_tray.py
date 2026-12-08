"""Slide-out pine matchbox half-open revealing red strike strip and bark matchsticks."""
import sand3d as s3d

PINE = ("pine", "#c89e68")
STRIKE = ("painted_metal", "#c43228")
BARK = ("bark", "#78482c")
TIP = ("painted_metal", "#f0ede0")


def build():
    parts = []
    # Outer sleeve (54 x 38 x 18) hollowed inside
    sleeve = s3d.box("matchbox_sleeve", 54, 38, 18)
    sleeve = s3d.at(sleeve, z=0)
    cavity = s3d.at(s3d.box("sleeve_cavity", 50, 34, 14), x=4, z=2)
    sleeve = s3d.cut(sleeve, cavity)
    parts.append(s3d.material(sleeve, *PINE))

    # Red strike strip on side of sleeve
    parts.append(s3d.material(s3d.at(s3d.box("strike_strip", 44, 10, 10), x=0, y=-14, z=4), *STRIKE))

    # Inner sliding tray pulled out +22 mm along +X
    tray_outer = s3d.at(s3d.box("inner_tray", 48, 32, 12), x=22, z=2)
    tray_cav = s3d.at(s3d.box("tray_cavity", 44, 28, 10), x=22, z=4)
    tray = s3d.cut(tray_outer, tray_cav)
    parts.append(s3d.material(tray, *PINE))

    # Bark matchsticks inside tray
    for i in range(4):
        mx = 10 + i * 10
        parts.append(s3d.material(s3d.at(s3d.box(f"matchstick_{i}", 10, 10, 10), x=mx, y=-6, z=4), *BARK))
        parts.append(s3d.material(s3d.at(s3d.box(f"match_tip_{i}", 10, 10, 4), x=mx, y=6, z=4), *TIP))

    return s3d.assembly("matchbox_wooden_tray", *parts)
