"""Stylized low-poly festival VIP check-in podium with brass crest and dual tablets."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1C1E22")
BRASS = ("brass", "#D4A83A")
VELVET = ("velvet", "#7A1F3A")
SCREEN = ("glass", "#48E8FF")

WIDTH = 1100
DEPTH = 780
HEIGHT = 1280


def build():
    parts = []
    # Curved reception desk (z = 0..1040)
    desk_outer = s3d.at(
        s3d.material(s3d.extrude("vip_desk_outer", s3d.ellipse(1100, 780), 1040), *DARK_METAL),
        z=0,
    )
    desk_cavity = s3d.at(
        s3d.box("vip_desk_cavity", 920, 620, 920),
        y=-120,
        z=60,
    )
    desk = s3d.cut(desk_outer, desk_cavity)
    parts.append(desk)

    # Brass crest plate on front (-Y)
    with s3d.facets(8):
        crest = s3d.at(
            s3d.material(s3d.cylinder("vip_brass_crest", 260, 24), *BRASS),
            y=-376,
            z=560,
            rx=90,
        )
        parts.append(crest)

    # Dual tablet stands on top (z = 1040..1280)
    for side, tx in [("left", -280), ("right", 280)]:
        stand = s3d.at(
            s3d.material(s3d.box(f"vip_tablet_stand_{side}", 180, 140, 200), *DARK_METAL),
            x=tx,
            y=60,
            z=1040,
        )
        screen = s3d.at(
            s3d.material(s3d.box(f"vip_tablet_screen_{side}", 160, 20, 140), *SCREEN),
            x=tx,
            y=-16,
            z=1100,
            rx=-18,
        )
        parts.extend([stand, screen])

    # Velvet rope hooks on front flanks
    for side, hx in [("left", -420), ("right", 420)]:
        hook = s3d.at(
            s3d.material(s3d.box(f"vip_velvet_hook_{side}", 40, 40, 120), *VELVET),
            x=hx,
            y=-320,
            z=760,
        )
        parts.append(hook)

    return s3d.assembly("ev_festival_booth_vip_checkin_podium", *parts)
