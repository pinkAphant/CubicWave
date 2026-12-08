"""Compact travel massage gun with flared grip, LCD ring, and bullet tip."""
import sand3d as s3d

BLUE = ("painted_metal", "#325478")
RUBBER = ("rubber", "#26282C")
DARK = ("plastic", "#3A3D44")
LCD = ("light", "#62E8FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("flared_grip_base", 56, 24, 42), *RUBBER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grip_stem", 34, 118), *RUBBER), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_body", 64, 128), *BLUE), z=142))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rear_lcd_ring", 68, 16), *DARK), z=270))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lcd_display", 42, 10), *LCD), z=286))
        parts.append(s3d.at(s3d.material(s3d.cone("bullet_trigger_tip", 44, 56, 8), *DARK), z=296))
    parts.append(s3d.at(s3d.material(s3d.box("trigger_button", 18, 24, 34), *DARK), x=24, z=178))
    return s3d.assembly("massager_gun_bullet_tip", *parts)
