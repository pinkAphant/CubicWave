"""Dual-battery box-mod vape with OLED screen bezel, fire trigger, and sub-ohm tank (48x28x130 mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#23262C")
ACCENT = ("painted_metal", "#C92424")
SCREEN = ("light", "#38C4FF")
GLASS = ("glass", "#E6F4FA")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("mod_chassis", 46, 26, 84), *BODY), 4),
        s3d.at(s3d.material(s3d.box("oled_screen", 18, 4, 34), *SCREEN), y=-13, z=32),
        s3d.at(s3d.material(s3d.box("fire_trigger", 8, 12, 24), *ACCENT), x=-22, z=54),
        s3d.at(s3d.material(s3d.box("watt_btn_up", 6, 4, 6), *ACCENT), x=-4, y=-13, z=16),
        s3d.at(s3d.material(s3d.box("watt_btn_dn", 6, 4, 6), *ACCENT), x=4, y=-13, z=16),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_base", 24, 10), *STEEL), z=84))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_glass", 24, 22), *GLASS), z=94))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drip_tip", 12, 14), *ACCENT), z=116))
    return s3d.assembly("smoke_vape_box_mod", *parts)
