"""Stylized low-poly red carpet velvet check-in table with brass clipboard tray and guestbook."""
import sand3d as s3d

VELVET = ("velvet", "#1C1E22")
BRASS = ("brass", "#D8A84E")
GOLD = ("brass", "#E5B94E")
PAPER = ("plastic", "#F4F2EC")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Four dark steel legs at z=0..740
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-720, -300), (720, -300), (-720, 300), (720, 300))):
            leg = s3d.at(s3d.cylinder(f"table_leg_{i}", 48, 740), x=lx, y=ly, z=0)
            parts.append(s3d.material(leg, *STEEL))

    # Box-pleated velvet table top (1600 x 720 x 80 at z=740..820)
    top = s3d.at(s3d.box("velvet_tabletop", 1600, 720, 80), z=740)
    parts.append(s3d.material(top, *VELVET))

    # Brass clipboard tray on top (z=820..832)
    tray = s3d.at(s3d.box("brass_clipboard_tray", 320, 240, 12), x=-420, z=820)
    parts.append(s3d.material(tray, *BRASS))

    # Gold guestbook on top (z=820..844)
    book = s3d.at(s3d.box("gold_guestbook", 260, 190, 24), x=380, z=820)
    parts.append(s3d.material(book, *GOLD))

    return s3d.assembly("ev_red_carpet_velvet_checkin_table", *parts)
