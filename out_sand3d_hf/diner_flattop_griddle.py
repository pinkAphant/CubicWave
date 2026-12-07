"""Commercial 36-inch flat-top diner griddle on an open stainless stand."""
import sand3d as s3d

STEEL = ("brushed_steel", "#BDC4CC")
GRIDDLE = ("steel", "#52575E")
KNOB_BLK = ("plastic", "#22252A")


def build():
    parts = []
    # Open tubular 4-leg stand (920 x 744 x 720)
    for sx in (-440, 440):
        for sy in (-352, 352):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 40, 40, 720), *STEEL), x=sx, y=sy, z=0))

    # Lower sheet-pan shelf at z=220
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 840, 664, 20), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_bar_l", 40, 664, 20), *STEEL), x=-440, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_bar_r", 40, 664, 20), *STEEL), x=440, z=220))

    # Upper stainless burner housing (z=720..876)
    parts.append(s3d.at(s3d.material(s3d.box("burner_housing", 920, 744, 156), *STEEL), z=720))

    # 4 black plastic temperature knobs on front (y = -372)
    with s3d.facets(8):
        for i, kx in enumerate((-300, -100, 100, 300), 1):
            knob = s3d.material(s3d.cylinder(f"temp_knob_{i}", 48, 22), *KNOB_BLK)
            parts.append(s3d.at(knob, x=kx, y=-370, z=798, rx=90))

    # Heavy 24 mm-thick dark steel cooking griddle plate (z=876..900) + front grease trough
    parts.append(s3d.at(s3d.material(s3d.box("griddle_plate", 880, 644, 24), *GRIDDLE), y=30, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("grease_trough", 880, 56, 14), *STEEL), y=-320, z=876))

    # 120 mm-tall side and rear splash guards (z=900..1020)
    parts.append(s3d.at(s3d.material(s3d.box("splash_rear", 920, 20, 120), *STEEL), y=362, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("splash_left", 20, 724, 120), *STEEL), x=-450, y=-10, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("splash_right", 20, 724, 120), *STEEL), x=450, y=-10, z=900))

    return s3d.assembly("diner_flattop_griddle", *parts)
