"""Automated scrap-steel repeating crossbow turret with leaf-spring prod and laser sight."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
OLIVE = ("painted_metal", "#4C583E")
BOW_WOOD = ("steel", "#5C4030")
LASER = ("light", "#FF3828")

W, D, H = 820, 960, 1080


def build():
    parts = []
    # 3-leg steel tripod seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -240), (260, -240), (0, 320))):
            leg = s3d.at(s3d.cylinder(f"tripod_leg_{i}", 44, 620), x=lx, y=ly, z=0)
            parts.append(s3d.material(leg, *STEEL))

    # Motorized pan-head base + olive housing
    pan_base = s3d.at(s3d.cylinder("pan_head_base", 240, 80), z=580)
    housing = s3d.at(s3d.box("turret_housing", 220, 480, 220), z=660)
    mag_box = s3d.at(s3d.box("top_magazine_box", 140, 260, 140), y=40, z=880)
    parts.extend([
        s3d.material(pan_base, *STEEL),
        s3d.material(housing, *OLIVE),
        s3d.material(mag_box, *OLIVE),
    ])

    # Crossbow stock rail + leaf-spring bow prod + string
    stock = s3d.at(s3d.box("crossbow_stock", 64, 680, 56), y=-60, z=740)
    prod = s3d.at(s3d.box("leaf_spring_prod", W, 36, 28), y=-280, z=760)
    string = s3d.at(s3d.box("bow_string", 420, 16, 16), y=-140, z=760)
    parts.extend([
        s3d.material(stock, *BOW_WOOD),
        s3d.material(prod, *STEEL),
        s3d.material(string, *STEEL),
    ])

    # Red laser sight emitter on top reaching z=1080
    with s3d.facets(8):
        laser = s3d.at(s3d.cylinder("laser_sight", 48, 120), y=-120, z=960)
        parts.append(s3d.material(laser, *LASER))

    return s3d.assembly("scrap_crossbow_auto_turret", *parts)
