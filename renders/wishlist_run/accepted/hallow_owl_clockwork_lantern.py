"""Steampunk bronze owl holding a glowing amber lantern."""
import sand3d as s3d

BRASS = ("brass", "#8c6d32")
DARK_BRASS = ("brass", "#5e4824")
BOOK = ("leather", "#5b3026")
PAGES = ("fabric", "#d8c8a8")
AMBER = ("light", "#ffb84d")
EYE = ("light", "#ffe08a")


def build():
    parts = []
    with s3d.facets(8):
        # Book stack base (160 x 140 x 44)
        parts.append(s3d.at(s3d.material(s3d.box("book_bottom", 160, 140, 22), *BOOK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("book_pages", 148, 128, 12), *PAGES), z=22))
        parts.append(s3d.at(s3d.material(s3d.box("book_top", 152, 132, 10), *BOOK), z=34))

        # Owl body (z=44..170)
        parts.append(s3d.at(s3d.material(s3d.cylinder("owl_body", 104, 126), *BRASS), z=44))
        parts.append(s3d.at(s3d.material(s3d.sphere("owl_head", 92), *BRASS), z=148))

        # Folded wings
        for side, wx in [("left", -52), ("right", 52)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"owl_wing_{side}", 18, 64, 88), *DARK_BRASS), x=wx, z=64))

        # Gear-rimmed eyes (rx=90 centers Z at z=194, range 182..206)
        for side, ex in [("left", -22), ("right", 22)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gear_eye_{side}", 30, 12), *DARK_BRASS), x=ex, y=-42, z=194, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"eye_glow_{side}", 16, 14), *EYE), x=ex, y=-44, z=194, rx=90))

        # Horn tufts (z=200..240)
        for side, hx in [("left", -28), ("right", 28)]:
            parts.append(s3d.at(s3d.material(s3d.cone(f"horn_tuft_{side}", 22, 40), *BRASS), x=hx, z=200))

        # Amber lantern held in front (z=44..124)
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 56, 12), *DARK_BRASS), y=-62, z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glow", 40, 44), *AMBER), y=-62, z=56))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cap", 56, 12), *DARK_BRASS), y=-62, z=100))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_roof", 60, 24), *BRASS), y=-62, z=112))

    return s3d.assembly("hallow_owl_clockwork_lantern", *parts)
