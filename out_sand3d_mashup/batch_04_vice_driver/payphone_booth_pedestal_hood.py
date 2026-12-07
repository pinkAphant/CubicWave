"""Open-sided acoustic stainless pedestal payphone hood (660x560x2080mm)."""
import sand3d as s3d

FRAME = ("aluminium", "#A4AEB8")
ACCENT = ("painted_metal", "#0077B6")
LIGHT = ("light", "#38E8FF")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Open pedestal post with stainless acoustic hood
    parts.append(s3d.material(s3d.box("base_plate_1", 380, 380, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("ped_post_2", 120, 1280), *FRAME), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("hood_back_3", 660, 40, 760), *FRAME), y=240, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("hood_l_4", 40, 520, 760), *FRAME), x=-310, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("hood_r_5", 40, 520, 760), *FRAME), x=310, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("hood_top_6", 660, 560, 80), *ACCENT), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("sign_strip_7", 580, 24, 56), *LIGHT), y=-284, z=2012))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_8", 240, 150, 480), *STEEL), y=160, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_9", 140, 24, 140), *CHROME), y=82, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_10", 90, 24, 90), *CHROME), y=82, z=1390))
    parts.append(s3d.at(s3d.material(s3d.box("handset_11", 56, 60, 210), *STEEL), x=-95, y=82, z=1530))
    return s3d.assembly("payphone_booth_pedestal_hood", *parts)
