"""Hard protective SD card wallet with two protruding memory cards (82x56x14 mm)."""
import sand3d as s3d

CASE = ("plastic", "#23262C")
CARD1 = ("plastic", "#2A68C8")
CARD2 = ("plastic", "#D42626")
GOLD = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("sd_wallet", 78, 54, 14), *CASE), 2),
        s3d.at(s3d.material(s3d.box("sd_card_1", 32, 24, 3), *CARD1), x=-44, y=-12, z=5),
        s3d.at(s3d.material(s3d.box("sd_card_2", 32, 24, 3), *CARD2), x=-44, y=14, z=5),
        s3d.at(s3d.material(s3d.box("sd_pins_1", 6, 20, 3), *GOLD), x=-56, y=-12, z=5),
    ]
    return s3d.assembly("junk_sd_card_case_holder", *parts)
