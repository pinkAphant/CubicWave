"""Spooky wrought-iron spiderweb party entryway arch with radial web struts and apex spider."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
WEB = ("steel", "#52525B")
SPIDER = ("plastic", "#181A1E")

WIDTH = 1600
DEPTH = 420
HEIGHT = 2150


def build():
    parts = []
    # Twin lattice columns at x = +/-720 (width 1600 mm)
    for side, cx in [("left", -720), ("right", 720)]:
        base_plate = s3d.at(
            s3d.material(s3d.box(f"arch_base_{side}", 160, DEPTH, 40), *STEEL),
            x=cx,
            y=0,
            z=0,
        )
        col_l = s3d.at(
            s3d.material(s3d.box(f"arch_col_l_{side}", 40, 40, 1360), *STEEL),
            x=cx - 60,
            y=0,
            z=40,
        )
        col_r = s3d.at(
            s3d.material(s3d.box(f"arch_col_r_{side}", 40, 40, 1360), *STEEL),
            x=cx + 60,
            y=0,
            z=40,
        )
        parts.extend([base_plate, col_l, col_r])

    # Overhead arch beam at z=1400..1440 (width 1600 mm)
    arch_beam = s3d.at(
        s3d.material(s3d.box("arch_top_beam", WIDTH, 80, 40), *STEEL),
        x=0,
        y=0,
        z=1400,
    )
    parts.append(arch_beam)

    # Radial spiderweb struts spanning between columns under arch beam
    with s3d.facets(8):
        for i in range(5):
            sx = -560 + i * 280
            strut = s3d.at(
                s3d.material(s3d.cylinder(f"web_strut_{i}", 16, 1360), *WEB),
                x=sx,
                y=0,
                z=40,
            )
            parts.append(strut)

        # Giant spider perched at apex (z=1440..2150)
        spider_body = s3d.at(
            s3d.material(s3d.sphere("apex_spider_body", 220), *SPIDER),
            x=0,
            y=0,
            z=1560,
        )
        spider_head = s3d.at(
            s3d.material(s3d.sphere("apex_spider_head", 120), *SPIDER),
            x=0,
            y=-140,
            z=1620,
        )
        parts.extend([spider_body, spider_head])

        for i, lx in enumerate([-180, -110, 110, 180]):
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"spider_leg_{i}", 20, 260), *SPIDER),
                x=lx,
                y=0,
                z=1640,
                ry=25 if lx < 0 else -25,
            )
            parts.append(leg)

    return s3d.assembly("hallow_spiderweb_arch_portal", *parts)
