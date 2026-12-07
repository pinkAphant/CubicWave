"""Traditional wooden nutcracker soldier figurine on plinth (120x110x380 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2E1B")
BLACK = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#C82323")
GOLD = ("brass", "#E0B43A")
SKIN = ("birch", "#F0C8A0")
WHITE = ("snow", "#F2F2EE")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("plinth", 110, 100, 26), *WALNUT), 3),
        s3d.at(s3d.material(s3d.box("boot_l", 32, 46, 56), *BLACK), x=-22, z=26),
        s3d.at(s3d.material(s3d.box("boot_r", 32, 46, 56), *BLACK), x=22, z=26),
        s3d.at(s3d.material(s3d.box("leg_l", 28, 32, 55), *WHITE), x=-22, z=82),
        s3d.at(s3d.material(s3d.box("leg_r", 28, 32, 55), *WHITE), x=22, z=82),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("tunic", 82, 58, 105), *RED), 6), z=137),
        s3d.at(s3d.material(s3d.box("belt", 86, 62, 14), *BLACK), z=160),
        s3d.at(s3d.material(s3d.box("buckle", 22, 66, 20), *GOLD), z=157),
        s3d.at(s3d.material(s3d.box("arm_l", 22, 26, 90), *RED), x=-52, z=148),
        s3d.at(s3d.material(s3d.box("arm_r", 22, 26, 90), *RED), x=52, z=148),
        s3d.at(s3d.material(s3d.box("head", 64, 58, 66), *SKIN), z=242),
        s3d.at(s3d.material(s3d.box("beard", 44, 16, 48), *WHITE), y=-26, z=225),
        s3d.at(s3d.material(s3d.box("shako_hat", 74, 70, 72), *BLACK), z=308),
        s3d.at(s3d.material(s3d.box("hat_badge", 24, 12, 24), *GOLD), y=-34, z=334),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("hand_l", 22), *SKIN), x=-52, z=134))
        parts.append(s3d.at(s3d.material(s3d.sphere("hand_r", 22), *SKIN), x=52, z=134))
    return s3d.assembly("xmas_nutcracker_soldier", *parts)
