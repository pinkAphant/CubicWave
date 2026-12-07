"""Sunset Sarsaparilla star-badge Mojave beverage cooler (880x680x1880mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#9E4F22")
TRIM = ("painted_metal", "#E5C158")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FFBC42")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-352, 352):
        for ly in (-244, 244):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 880, 680, 1660), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 896, 24, 96), *TRIM), y=-340, z=843))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 404, 28, 796), *CHROME), x=-140, y=-340, z=810))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 352, 12, 697), *GLASS), x=-140, y=-346, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 334, 12, 664), *GLOW), x=-140, y=-312, z=876))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 193, 32, 340), *CHROME), x=246, y=-346, z=943))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 492, 44, 240), *DARK), x=0, y=-340, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=281, y=-367, z=611))
    parts.append(s3d.at(s3d.material(s3d.box("crown_cap", 904, 696, 140), *TRIM), z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("crown_neon_bar", 704, 20, 84), *GLOW), y=-353, z=1768))
    return s3d.assembly("nuka_vending_sunset_sarsaparilla", *parts)
