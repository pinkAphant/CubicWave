"""Vim! green-enamel Far Harbor coastal soda machine (840x660x1860mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#2E6E46")
TRIM = ("painted_metal", "#E2DFC8")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#8CFFB0")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-336, 336):
        for ly in (-237, 237):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 840, 660, 1580), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 856, 24, 96), *TRIM), y=-330, z=806))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 386, 28, 758), *CHROME), x=-134, y=-330, z=775))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 336, 12, 663), *GLASS), x=-134, y=-336, z=822))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 319, 12, 632), *GLOW), x=-134, y=-303, z=838))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 184, 32, 340), *CHROME), x=235, y=-336, z=901))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 470, 44, 240), *DARK), x=0, y=-330, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=268, y=-356, z=585))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("retro_dome_top", 633, 200), *MAIN), z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_badge", 604, 22, 110), *GLOW), y=-336, z=1520))
    return s3d.assembly("nuka_vending_vim_coastal", *parts)
