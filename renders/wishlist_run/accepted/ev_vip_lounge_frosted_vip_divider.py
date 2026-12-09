"""Floor-standing brushed steel club partition framing 3 frosted glass privacy panels."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
FROST = ("glass", "#CCE2EE")
ETCH = ("glass", "#E6F2F8")


def build():
    parts = []
    # Brushed steel floor-standing partition frame (1800 x 420 x 1950)
    for sx in (-880, 880):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{sx}", 40, 40, 1950), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 40, 40), *STEEL), z=1910))
    parts.append(s3d.at(s3d.material(s3d.box("mid_rail", 1720, 32, 32), *STEEL), z=960))
    parts.append(s3d.at(s3d.material(s3d.box("bot_rail", 1720, 32, 32), *STEEL), z=120))

    # 3 frosted glass geometric-etched privacy panels
    for px in (-580, 0, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"frost_panel_{px}", 540, 16, 1740), *FROST), x=px, z=150))
        parts.append(s3d.at(s3d.material(s3d.box(f"etch_band_{px}", 540, 22, 120), *ETCH), x=px, z=1100))

    return s3d.assembly("ev_vip_lounge_frosted_vip_divider", *parts)
