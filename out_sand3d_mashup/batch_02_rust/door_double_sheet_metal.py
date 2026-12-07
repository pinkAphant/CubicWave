"""Double sheet-metal base doors with horizontal weld seams and codelock 1880x260x2240 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5862")
FRAME = ("steel", "#383E44")
TRIM = ("brushed_steel", "#6E767E")
KEYPAD = ("plastic", "#202327")
LED = ("light", "#30E660")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1880, 260, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 260, 2192), *FRAME), x=-885, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 260, 2192), *FRAME), x=885, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1880, 260, 130), *FRAME), z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_l", 814, 68, 2050), *STEEL), x=-413, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_r", 814, 68, 2050), *STEEL), x=413, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_-413", 754, 26, 70), *TRIM), x=-413, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_-413", 754, 26, 70), *TRIM), x=-413, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_413", 754, 26, 70), *TRIM), x=413, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_413", 754, 26, 70), *TRIM), x=413, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 112, 46, 160), *KEYPAD), x=100, y=-52, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("led_ind", 40, 14, 24), *LED), x=100, y=-76, z=1158))
    return s3d.assembly("door_double_sheet_metal", *parts)
