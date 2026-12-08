"""Trick-or-treat candy kiosk booth with striped awning and cauldrons."""
import sand3d as s3d

OAK = ("oak", "#5A3B24")
ORANGE = ("fabric", "#E86A1E")
DARK = ("fabric", "#222026")
LANTERN = ("light", "#FFA428")
CAULDRON = ("plastic", "#24262B")

W, D, H = 1600, 780, 2150


def build():
    parts = []
    # Oak plank counter seated at z=0
    counter = s3d.at(s3d.material(s3d.box("oak_counter", 1480, 560, 920), *OAK), y=60, z=0)
    parts.append(counter)

    # Twin lantern posts + striped scalloped awning
    for sx in (-680, 680):
        post = s3d.at(s3d.material(s3d.box(f"lantern_post_{sx}", 64, 64, 2020), *OAK), x=sx, y=220, z=0)
        lamp = s3d.at(s3d.material(s3d.box(f"lantern_glow_{sx}", 110, 110, 130), *LANTERN), x=sx, y=220, z=2020)
        parts.extend([post, lamp])

    awning = s3d.at(s3d.material(s3d.box("awning_orange", 1560, 780, 44), *ORANGE), y=-20, z=1920, rx=12)
    stripe = s3d.at(s3d.material(s3d.box("awning_dark_stripe", 1560, 220, 48), *DARK), y=-220, z=1945, rx=12)
    parts.extend([awning, stripe])

    # Three candy cauldrons on counter
    with s3d.facets(8):
        for i, cx in enumerate((-420, 0, 420)):
            pot = s3d.at(s3d.material(s3d.cylinder(f"candy_cauldron_{i}", 220, 180), *CAULDRON), x=cx, y=-40, z=920)
            parts.append(pot)

    return s3d.assembly("sd_haunted_candy_arch_wooden_trick_booth", *parts)
