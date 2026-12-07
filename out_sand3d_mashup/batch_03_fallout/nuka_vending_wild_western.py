"""Nuka-Wild brass-trimmed root-beer saloon vending machine (900x700x1940mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6E4226")
TRIM = ("painted_metal", "#C89B3C")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DDF2F8")
GLOW = ("light", "#FFCF66")
DARK = ("steel", "#222428")


def build():
    parts = []
    for lx in (-360, 360):
        for ly in (-252, 252):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{lx}_{ly}", 72, 72, 80), *DARK), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 900, 700, 1720), *MAIN), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_trim_band", 916, 24, 96), *TRIM), y=-350, z=871))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_frame", 414, 28, 825), *CHROME), x=-144, y=-350, z=836))
    parts.append(s3d.at(s3d.material(s3d.box("bottle_window_glass", 360, 12, 722), *GLASS), x=-144, y=-357, z=888))
    parts.append(s3d.at(s3d.material(s3d.box("interior_backlight", 342, 12, 688), *GLOW), x=-144, y=-322, z=905))
    parts.append(s3d.at(s3d.material(s3d.box("coin_mech_plate", 198, 32, 340), *CHROME), x=252, y=-357, z=974))
    parts.append(s3d.at(s3d.material(s3d.box("dispense_chute", 504, 44, 240), *DARK), x=0, y=-350, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 28, 48, 220), *CHROME), x=288, y=-378, z=630))
    parts.append(s3d.at(s3d.material(s3d.box("crown_cap", 924, 716, 140), *TRIM), z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("crown_neon_bar", 720, 20, 84), *GLOW), y=-364, z=1828))
    return s3d.assembly("nuka_vending_wild_western", *parts)
