"""Back-to-back dual street-island payphone station (820x1040x2160mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#525C68")
ACCENT = ("painted_metal", "#00A8E8")
LIGHT = ("light", "#FFE45E")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Back-to-back twin island payphone station
    parts.append(s3d.material(s3d.box("plinth_1", 780, 880, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("center_spine_2", 760, 120, 1940), *FRAME), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_3", 820, 1040, 140), *ACCENT), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("glow_f_4", 720, 24, 80), *LIGHT), y=-524, z=2050))
    parts.append(s3d.at(s3d.material(s3d.box("glow_b_5", 720, 24, 80), *LIGHT), y=524, z=2050))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_6", 240, 150, 480), *STEEL), y=-135, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_7", 140, 24, 140), *CHROME), y=-213, z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_8", 90, 24, 90), *CHROME), y=-213, z=1210))
    parts.append(s3d.at(s3d.material(s3d.box("handset_9", 56, 60, 210), *STEEL), x=-95, y=-213, z=1350))
    parts.append(s3d.at(s3d.material(s3d.box("phone_b_10", 240, 150, 480), *STEEL), y=135, z=1140))
    return s3d.assembly("payphone_booth_back_to_back", *parts)
