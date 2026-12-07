"""Nuka-Dark obsidian-and-brass speakeasy bottle vendor (860x680x1920mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#242226")
TRIM = ("painted_metal", "#C99B3B")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FF9A3C")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-344, 344):
        for ly in (-244, 244):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 860, 680, 1700), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 876, 24, 96), *TRIM), y=-340, z=862))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 395, 28, 816), *CHROME), x=-137, y=-340, z=828))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 344, 12, 714), *GLASS), x=-137, y=-346, z=879))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 326, 12, 680), *GLOW), x=-137, y=-312, z=896))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 189, 32, 340), *CHROME), x=240, y=-346, z=964))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 481, 44, 240), *DARK), x=0, y=-340, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=275, y=-367, z=624))
    parts.append(s3d.at(s3d.material(s3d.box("flat_marquee_box", 860, 680, 140), *MAIN), z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_sign_glow", 739, 18, 96), *GLOW), y=-346, z=1802))
    return s3d.assembly("nuka_vending_nuka_dark", *parts)
