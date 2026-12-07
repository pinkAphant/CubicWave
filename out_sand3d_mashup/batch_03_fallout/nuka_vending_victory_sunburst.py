"""Nuka-Cola Victory orange-and-gold sunburst vending machine (860x680x1900mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#D9621E")
TRIM = ("painted_metal", "#F0C846")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FFB84D")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-344, 344):
        for ly in (-244, 244):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 860, 680, 1680), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 876, 24, 96), *TRIM), y=-340, z=852))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 395, 28, 806), *CHROME), x=-137, y=-340, z=819))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 344, 12, 705), *GLASS), x=-137, y=-346, z=869))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 326, 12, 672), *GLOW), x=-137, y=-312, z=886))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 189, 32, 340), *CHROME), x=240, y=-346, z=953))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 481, 44, 240), *DARK), x=0, y=-340, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=275, y=-367, z=617))
    parts.append(s3d.at(s3d.material(s3d.box("crown_cap", 884, 696, 140), *TRIM), z=1760))
    parts.append(s3d.at(s3d.material(s3d.box("crown_neon_bar", 688, 20, 84), *GLOW), y=-353, z=1788))
    return s3d.assembly("nuka_vending_victory_sunburst", *parts)
