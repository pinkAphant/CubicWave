"""Ice-cold double-wide Vault-Tec commissary Nuka dispenser (1320x740x1980mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#A82424")
TRIM = ("painted_metal", "#D8D4C4")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FFE69E")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-528, 528):
        for ly in (-266, 266):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 1320, 740, 1760), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 1336, 24, 96), *TRIM), y=-370, z=889))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 607, 28, 844), *CHROME), x=-211, y=-370, z=854))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 528, 12, 739), *GLASS), x=-211, y=-377, z=907))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 501, 12, 704), *GLOW), x=-211, y=-340, z=924))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 290, 32, 340), *CHROME), x=369, y=-377, z=995))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 739, 44, 240), *DARK), x=0, y=-370, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=422, y=-399, z=643))
    parts.append(s3d.at(s3d.material(s3d.box("flat_marquee_box", 1320, 740, 140), *MAIN), z=1840))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_sign_glow", 1135, 18, 96), *GLOW), y=-377, z=1862))
    return s3d.assembly("nuka_vending_double_wide", *parts)
