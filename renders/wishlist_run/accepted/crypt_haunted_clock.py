"""Haunted crypt grandfather clock with glowing dial and brass weights."""
import sand3d as s3d

WALNUT = ("walnut", "#422A1C")
GLASS = ("glass", "#C8E0E8")
BRASS = ("brass", "#D8A84E")
DIAL = ("light", "#88FF68")

WIDTH = 660
DEPTH = 440
HEIGHT = 2180


def build():
    parts = []
    # Carved walnut case (660 x 440 x 2180)
    plinth = s3d.at(s3d.material(s3d.box("walnut_plinth", WIDTH, DEPTH, 120), *WALNUT), z=0)
    back = s3d.at(s3d.material(s3d.box("walnut_back", WIDTH, 40, HEIGHT - 120), *WALNUT), y=200, z=120)
    side_l = s3d.at(s3d.material(s3d.box("walnut_side_l", 40, DEPTH - 40, HEIGHT - 120), *WALNUT), x=-310, y=-20, z=120)
    side_r = s3d.at(s3d.material(s3d.box("walnut_side_r", 40, DEPTH - 40, HEIGHT - 120), *WALNUT), x=310, y=-20, z=120)
    hood = s3d.at(s3d.material(s3d.box("walnut_hood", WIDTH, DEPTH - 40, 420), *WALNUT), y=-20, z=1760)
    crown = s3d.at(s3d.material(s3d.box("walnut_crown", WIDTH, DEPTH, 80), *WALNUT), z=2100)
    mid_shelf = s3d.at(s3d.material(s3d.box("walnut_mid_shelf", WIDTH - 80, DEPTH - 40, 40), *WALNUT), y=-20, z=1120)
    parts.extend([plinth, back, side_l, side_r, hood, crown, mid_shelf])

    # Glass pendulum door (inset 4 mm from front face of side stiles)
    door_frame = s3d.at(s3d.material(s3d.box("glass_door_frame", WIDTH - 80, 24, 1000), *WALNUT), y=-192, z=120)
    door_glass = s3d.at(s3d.material(s3d.box("glass_door_pane", WIDTH - 160, 12, 860), *GLASS), y=-192, z=190)
    parts.extend([door_frame, door_glass])

    # Brass pendulum bob & weights
    with s3d.facets(8):
        pend_rod = s3d.at(s3d.material(s3d.cylinder("pendulum_rod", 16, 560), *BRASS), y=-40, z=420)
        pend_bob = s3d.at(s3d.material(s3d.sphere("pendulum_bob", 120), *BRASS), y=-40, z=320)
        weight_l = s3d.at(s3d.material(s3d.cylinder("brass_weight_l", 48, 220), *BRASS), x=-120, y=40, z=680)
        weight_r = s3d.at(s3d.material(s3d.cylinder("brass_weight_r", 48, 220), *BRASS), x=120, y=40, z=680)
        parts.extend([pend_rod, pend_bob, weight_l, weight_r])

    # Eerie glowing dial
    with s3d.facets(10):
        dial = s3d.at(s3d.material(s3d.cylinder("eerie_dial", 280, 24), *DIAL), y=-196, z=1480, rx=90)
        parts.append(dial)

    return s3d.assembly("crypt_haunted_clock", *parts)
