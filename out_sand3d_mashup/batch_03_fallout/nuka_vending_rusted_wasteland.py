"""Weathered rusted-red wasteland salvaged Nuka-Cola machine (860x680x1900mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#7A3428")
TRIM = ("painted_metal", "#8A7D6B")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#D6B268")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-344, 344):
        for ly in (-244, 244):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 860, 680, 1620), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 876, 24, 96), *TRIM), y=-340, z=825))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 395, 28, 777), *CHROME), x=-137, y=-340, z=792))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 344, 12, 680), *GLASS), x=-137, y=-346, z=841))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 326, 12, 648), *GLOW), x=-137, y=-312, z=857))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 189, 32, 340), *CHROME), x=240, y=-346, z=922))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 481, 44, 240), *DARK), x=0, y=-340, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=275, y=-367, z=598))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("retro_dome_top", 652, 200), *MAIN), z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_badge", 619, 22, 110), *GLOW), y=-346, z=1560))
    return s3d.assembly("nuka_vending_rusted_wasteland", *parts)
