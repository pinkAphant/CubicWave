"""Art-deco pastel Miami boardwalk periodical booth (2100x1280x2520mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#48C4C8")
ACCENT = ("painted_metal", "#FF5DA2")
TRIM = ("painted_metal", "#FFE66D")
GLASS = ("glass", "#DFF0F5")
STEEL = ("steel", "#262A30")
PAPER = ("plastic", "#F2EFE9")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Full enclosed street newsstand kiosk with counter, racks, awning, and sign
    parts.append(s3d.material(s3d.box("base_box_1", 2200, 1280, 920), *BODY))
    parts.append(s3d.at(s3d.material(s3d.box("counter_ledge_2", 2320, 320, 56), *TRIM), y=-720, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall_3", 2200, 70, 1240), *BODY), y=605, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_4", 70, 1280, 1240), *BODY), x=-1065, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_5", 70, 1280, 1240), *BODY), x=1065, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("front_glass_6", 2040, 24, 1140), *GLASS), y=-600, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("display_stack_7", 380, 180, 260), *PAPER), x=-720, y=-700, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("display_stack_8", 380, 180, 260), *PAPER), x=-240, y=-700, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("display_stack_9", 380, 180, 260), *PAPER), x=240, y=-700, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("display_stack_10", 380, 180, 260), *PAPER), x=720, y=-700, z=936))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab_11", 2340, 1420, 160), *ACCENT), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("awning_12", 2300, 520, 80), *ACCENT), y=-880, z=2060, rx=-22))
    parts.append(s3d.at(s3d.material(s3d.box("sign_box_13", 1600, 220, 280), *BODY), y=-300, z=2320))
    parts.append(s3d.at(s3d.material(s3d.box("sign_glow_14", 1480, 240, 180), *LIGHT), y=-300, z=2370))
    return s3d.assembly("newsstand_deco_boardwalk", *parts)
