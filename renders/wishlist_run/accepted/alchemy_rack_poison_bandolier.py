"""Assassin Poison Vial Stand 440x340x680 mm seated at z=0: dark oak A-frame stand holding a leather bandolier belt loaded with eight green-glowing venom vials."""
import sand3d as s3d

OAK = ("oak", "#3A281C")
LEATHER = ("leather", "#482E1E")
GLASS = ("glass", "#B8FF98")
CORK = ("bark", "#6E4A2E")

W, D, H = 440, 340, 680


def build():
    parts = []
    # Dark oak A-frame stand: two side uprights + crossbars
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 40, 40, 620), *OAK),
                            x=sx * (W / 2 - 20), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_low", W - 80, 36, 36), *OAK), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_mid", W - 80, 36, 36), *OAK), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_top", W - 80, 36, 36), *OAK), z=620))

    # Leather bandolier belt draped across the stand
    parts.append(s3d.at(s3d.material(s3d.box("bandolier_belt", W - 60, 26, 90), *LEATHER), z=356))

    # Eight green-glowing venom vials in two rows of four
    with s3d.facets(8):
        for i in range(4):
            x = -135 + i * 90
            for j, z in enumerate((156, 376)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"venom_vial_{i}_{j}", 44, 120), *GLASS),
                                    x=x, z=z))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"venom_cork_{i}_{j}", 26, 30), *CORK),
                                    x=x, z=z + 120))
    return s3d.assembly("alchemy_rack_poison_bandolier", *parts)
