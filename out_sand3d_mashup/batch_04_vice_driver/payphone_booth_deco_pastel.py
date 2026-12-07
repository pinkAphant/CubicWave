"""Pastel turquoise Miami Beach art-deco payphone kiosk (960x900x2320mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#48C4C8")
ACCENT = ("painted_metal", "#FF5DA2")
LIGHT = ("light", "#FFE66D")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Full-enclosure phone booth frame, glass panels, roof light, and payphone
    parts.append(s3d.material(s3d.box("floor_base_1", 920, 920, 50), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("post_2", 60, 60, 2060), *FRAME), x=-430, y=-430, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("post_3", 60, 60, 2060), *FRAME), x=-430, y=430, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("post_4", 60, 60, 2060), *FRAME), x=430, y=-430, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("post_5", 60, 60, 2060), *FRAME), x=430, y=430, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back_6", 800, 16, 1780), *GLASS), y=430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left_7", 16, 800, 1780), *GLASS), x=-430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right_8", 16, 800, 1780), *GLASS), x=430, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("kick_back_9", 800, 32, 200), *ACCENT), y=430, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_10", 780, 280, 36), *STEEL), y=280, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_11", 240, 150, 480), *STEEL), y=350, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_12", 140, 24, 140), *CHROME), y=272, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_13", 90, 24, 90), *CHROME), y=272, z=1150))
    parts.append(s3d.at(s3d.material(s3d.box("handset_14", 56, 60, 210), *STEEL), x=-95, y=272, z=1290))
    parts.append(s3d.at(s3d.material(s3d.box("roof_cap_15", 960, 960, 150), *ACCENT), z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("sign_band_16", 840, 980, 90), *LIGHT), z=2140))
    parts.append(s3d.at(s3d.material(s3d.box("deco_fin_17", 180, 960, 120), *ACCENT), z=2260))
    return s3d.assembly("payphone_booth_deco_pastel", *parts)
