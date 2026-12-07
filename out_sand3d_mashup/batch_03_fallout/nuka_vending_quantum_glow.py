"""Nuka-Cola Quantum glowing blue-cobalt vending machine (880x700x1960mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#1E4B9E")
TRIM = ("painted_metal", "#C8D6E8")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#38E4FF")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-352, 352):
        for ly in (-252, 252):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 880, 700, 1680), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 896, 24, 96), *TRIM), y=-350, z=852))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 404, 28, 806), *CHROME), x=-140, y=-350, z=819))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 352, 12, 705), *GLASS), x=-140, y=-357, z=869))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 334, 12, 672), *GLOW), x=-140, y=-322, z=886))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 193, 32, 340), *CHROME), x=246, y=-357, z=953))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 492, 44, 240), *DARK), x=0, y=-350, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=281, y=-378, z=617))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("retro_dome_top", 672, 200), *MAIN), z=1760))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_badge", 633, 22, 110), *GLOW), y=-357, z=1620))
    return s3d.assembly("nuka_vending_quantum_glow", *parts)
