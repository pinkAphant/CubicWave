"""Blister card holding two shiny chrome CR2032 coin-cell batteries (88x58x8 mm)."""
import sand3d as s3d

CARD = ("plastic", "#245CA8")
BLISTER = ("glass", "#E6F2F6")
CHROME = ("chrome", "#E0E6EC")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("blister_card", 88, 58, 3), *CARD), 1),
        s3d.at(s3d.material(s3d.box("blister_bubble", 62, 34, 5), *BLISTER), z=3),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_1", 20, 4), *CHROME), x=-16, z=3))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_2", 20, 4), *CHROME), x=16, z=3))
    return s3d.assembly("junk_battery_coin_cr2032_card", *parts)
