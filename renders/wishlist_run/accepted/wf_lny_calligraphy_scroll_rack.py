"""Vertical red-couplet calligraphy scroll stand with walnut trestle frame."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2C1B")
RED = ("fabric", "#C92020")
OAK = ("oak", "#6B4226")
BRASS = ("brass", "#D6A84A")

WIDTH = 820
DEPTH = 320
HEIGHT = 1140


def build():
    parts = []
    # Walnut trestle frame (820 x 320 x 1140)
    for sx in (-1, 1):
        foot = s3d.at(
            s3d.material(s3d.box(f"trestle_foot_{sx}", 48, DEPTH, 48), *WALNUT),
            x=sx * (WIDTH // 2 - 24),
            z=0,
        )
        post = s3d.at(
            s3d.material(s3d.box(f"trestle_post_{sx}", 48, 48, HEIGHT - 48), *WALNUT),
            x=sx * (WIDTH // 2 - 24),
            z=48,
        )
        parts.extend([foot, post])

    crossbar = s3d.at(
        s3d.material(s3d.box("trestle_crossbar", WIDTH - 96, 44, 44), *WALNUT),
        z=HEIGHT - 44,
    )
    parts.append(crossbar)

    # Hanging red-couplet calligraphy banner (280 x 16 x 820)
    banner = s3d.at(
        s3d.material(s3d.box("calligraphy_banner", 280, 16, 820), *RED),
        z=220,
    )
    parts.append(banner)

    # Oak roller dowels and brass end caps
    for rz in (200, 1040):
        dowel = s3d.at(
            s3d.material(s3d.box(f"roller_dowel_{rz}", 320, 28, 28), *OAK),
            z=rz,
        )
        parts.append(dowel)
        for sx in (-1, 1):
            cap = s3d.at(
                s3d.material(s3d.box(f"brass_cap_{rz}_{sx}", 24, 36, 36), *BRASS),
                x=sx * 164,
                z=rz - 4,
            )
            parts.append(cap)

    return s3d.assembly("wf_lny_calligraphy_scroll_rack", *parts)
