import sand3d as s3d

WIDTH = 38
DEPTH = 18
HEIGHT = 68
GLASS = ("glass", "#EAF5F8")
ORANGE = ("plastic", "#E85D2A")
MINT = ("snow", "#F4F4EE")


def build():
    parts = [s3d.at(s3d.material(s3d.box("clear_pocket_box", 38, 18, 56), *GLASS), z=0)]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("orange_flip_cap", 38, 12), *ORANGE), z=56))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"white_pill_mint_{i}", 20, 10), *MINT), z=4 + i * 12))
    return s3d.assembly("mint_dispenser_flip_box", *parts)
