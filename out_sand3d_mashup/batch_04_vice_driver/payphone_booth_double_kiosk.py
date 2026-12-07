"""Twin side-by-side transit plaza payphone kiosk (1480x580x2120mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#3A4454")
ACCENT = ("painted_metal", "#E63946")
LIGHT = ("light", "#FFD166")
GLASS = ("glass", "#D8EEF5")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Twin side-by-side payphone kiosk with shared canopy
    parts.append(s3d.at(s3d.material(s3d.box("col_1", 80, 80, 2000), *FRAME), x=-660, y=220))
    parts.append(s3d.at(s3d.material(s3d.box("col_2", 80, 80, 2000), *FRAME), y=220))
    parts.append(s3d.at(s3d.material(s3d.box("col_3", 80, 80, 2000), *FRAME), x=660, y=220))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall_4", 1400, 40, 920), *FRAME), y=240, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("divider_5", 40, 520, 880), *GLASS), z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_6", 1380, 300, 36), *STEEL), y=80, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_7", 240, 150, 480), *STEEL), x=-340, y=160, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_8", 140, 24, 140), *CHROME), x=-340, y=82, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_9", 90, 24, 90), *CHROME), x=-340, y=82, z=1190))
    parts.append(s3d.at(s3d.material(s3d.box("handset_10", 56, 60, 210), *STEEL), x=-435, y=82, z=1330))
    parts.append(s3d.at(s3d.material(s3d.box("phone_box_11", 240, 150, 480), *STEEL), x=340, y=160, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_12", 140, 24, 140), *CHROME), x=340, y=82, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("coin_ret_13", 90, 24, 90), *CHROME), x=340, y=82, z=1190))
    parts.append(s3d.at(s3d.material(s3d.box("handset_14", 56, 60, 210), *STEEL), x=245, y=82, z=1330))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_15", 1480, 580, 140), *ACCENT), z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_glow_16", 1360, 26, 80), *LIGHT), y=-296, z=2010))
    return s3d.assembly("payphone_booth_double_kiosk", *parts)
