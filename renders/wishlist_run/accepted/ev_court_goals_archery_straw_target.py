"""Stylized low-poly archery straw target on a wooden 3-leg easel."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
SAND = ("sand", "#D4B46A")
RED = ("painted_metal", "#C83228")
WHITE = ("painted_metal", "#F2EFE6")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # 3-leg wooden easel seated at z=0
    for i, (lx, ly) in enumerate(((-320, -180), (320, -180), (0, 260))):
        leg = s3d.at(
            s3d.material(s3d.box(f"easel_leg_{i}", 48, 48, 1020), *PINE),
            x=lx,
            y=ly,
            z=0,
        )
        parts.append(leg)

    # Crossbar connecting front legs at z=320..368
    crossbar = s3d.at(
        s3d.material(s3d.box("easel_crossbar", 680, 44, 48), *PINE),
        x=0,
        y=-180,
        z=320,
    )
    parts.append(crossbar)

    # 920 mm coiled straw target boss (cylinder along Y, d=920, y=-440..+440)
    with s3d.facets(12):
        boss = s3d.at(
            s3d.material(s3d.cylinder("straw_target_boss", 920, 880), *SAND),
            x=0,
            y=440,
            z=1020,
            rx=90,
        )
        parts.append(boss)

        # Concentric painted rings on front face (y = -440)
        ring_red = s3d.at(
            s3d.material(s3d.cylinder("target_ring_red", 560, 16), *RED),
            x=0,
            y=-424,
            z=1020,
            rx=90,
        )
        ring_white = s3d.at(
            s3d.material(s3d.cylinder("target_ring_white", 320, 16), *WHITE),
            x=0,
            y=-432,
            z=1020,
            rx=90,
        )
        bullseye = s3d.at(
            s3d.material(s3d.cylinder("target_bullseye", 120, 16), *STEEL),
            x=0,
            y=-440,
            z=1020,
            rx=90,
        )
        parts.extend([ring_red, ring_white, bullseye])

    return s3d.assembly("ev_court_goals_archery_straw_target", *parts)
