"""Stylized low-poly red carpet velvet check-in table with brass clipboard tray and gold guestbook."""
import sand3d as s3d

VELVET = ("velvet", "#1C1E22")
BRASS = ("brass", "#D8A84E")
GOLD = ("brass", "#E8C15A")
PAPER = ("birch", "#F4F0E6")

WIDTH = 1600
DEPTH = 720
HEIGHT = 820


def build():
    parts = []
    # Four brass cylindrical legs at z=0..760
    with s3d.facets(8):
        for lx in (-720, 720):
            for ly in (-300, 300):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"table_leg_{lx}_{ly}", 48, 760), *BRASS),
                    x=lx,
                    y=ly,
                    z=0,
                )
                parts.append(leg)

    # Box-pleated velvet table skirt (open-bottom hollow box)
    skirt_outer = s3d.at(
        s3d.material(s3d.box("velvet_table_skirt", WIDTH, DEPTH, 760), *VELVET),
        z=0,
    )
    skirt_cav = s3d.at(
        s3d.box("skirt_cavity", WIDTH - 40, DEPTH - 40, 740),
        z=-10,
    )
    skirt = s3d.cut(skirt_outer, skirt_cav)
    parts.append(skirt)

    # Brass clipboard tray & gold guestbook on tabletop (z=760..820)
    tray = s3d.at(
        s3d.material(s3d.box("brass_clipboard_tray", 320, 220, 20), *BRASS),
        x=-380,
        y=0,
        z=760,
    )
    clipboard_paper = s3d.at(
        s3d.material(s3d.box("clipboard_paper", 280, 190, 14), *PAPER),
        x=-380,
        y=0,
        z=780,
    )
    guestbook = s3d.at(
        s3d.material(s3d.box("gold_guestbook", 260, 190, 44), *GOLD),
        x=360,
        y=0,
        z=760,
    )
    parts.extend([tray, clipboard_paper, guestbook])

    return s3d.assembly("ev_red_carpet_velvet_checkin_table", *parts)
