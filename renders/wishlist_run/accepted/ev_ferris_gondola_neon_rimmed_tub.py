"""Sleek dark fiberglass-look ferris gondola tub with neon LED chase strips and tinted visor."""
import sand3d as s3d

TUB_DARK = ("painted_metal", "#22262E")
NEON_PINK = ("light", "#FF44AA")
NEON_CYAN = ("light", "#38E8FF")
GLASS = ("glass", "#2A3B4E")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Twin suspension yokes + overhead crossbar (z = 0..1860)
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_{sx}", 44, 44, 1320), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_clamp_{sx}", 72, 72, 120), *STEEL), x=sx, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 1480, 56, 56), *STEEL), z=1804))

    # Sleek dark fiberglass-look tub (z = 220..1240)
    parts.append(s3d.at(s3d.material(s3d.box("gondola_tub", 1240, 1080, 1020), *TUB_DARK), z=220))
    # Neon pink LED chase strips along lower hull sides
    for sx in (-632, 632):
        parts.append(s3d.at(s3d.material(s3d.box(f"neon_strip_{sx}", 16, 960, 36), *NEON_PINK), x=sx, z=340))
    # Tinted windshield visor on front (+Y)
    parts.append(s3d.at(s3d.material(s3d.box("windshield_visor", 1120, 24, 420), *GLASS), y=548, z=820))
    # Cyan neon roof rim
    parts.append(s3d.at(s3d.material(s3d.box("roof_neon_rim", 1260, 1100, 28), *NEON_CYAN), z=1240))

    return s3d.assembly("ev_ferris_gondola_neon_rimmed_tub", *parts)
