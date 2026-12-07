"""Nuka-Cherry slimline narrow diner vending machine (680x620x1840mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#8C1A3B")
TRIM = ("painted_metal", "#E8D2D8")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FF5E8E")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-272, 272):
        for ly in (-223, 223):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 680, 620, 1560), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 696, 24, 96), *TRIM), y=-310, z=797))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 312, 28, 748), *CHROME), x=-108, y=-310, z=766))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 272, 12, 655), *GLASS), x=-108, y=-316, z=813))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 258, 12, 624), *GLOW), x=-108, y=-285, z=828))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 149, 32, 340), *CHROME), x=190, y=-316, z=891))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 380, 44, 240), *DARK), x=0, y=-310, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=217, y=-334, z=579))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("retro_dome_top", 595, 200), *MAIN), z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_badge", 489, 22, 110), *GLOW), y=-316, z=1500))
    return s3d.assembly("nuka_vending_cherry_slim", *parts)
