"""Nutcracker cavalry soldier on a rocking horse, 360 x 140 x 420 mm."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
WHITE = ("ceramic", "#FAF7F2")
RED = ("painted_metal", "#C92A2A")
BRASS = ("brass", "#D4A843")
SKIN = ("birch", "#F0C8A0")
BLACK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Curved oak rocker arcs seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rocker_{sx}", 24, 140, 24), *OAK),
                            x=sx * 168, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rocker_post_{sx}", 24, 24, 120), *OAK),
                            x=sx * 168, z=24))
    # Dappled white wooden horse body
    parts.append(s3d.at(s3d.material(s3d.box("horse_body", 240, 90, 110), *WHITE), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("horse_neck", 70, 60, 130), *WHITE),
                        x=110, z=200, ry=-20))
    parts.append(s3d.at(s3d.material(s3d.box("horse_head", 90, 56, 60), *WHITE),
                        x=150, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("horse_mane", 60, 20, 110), *BLACK),
                        x=70, z=230, ry=-20))
    parts.append(s3d.at(s3d.material(s3d.box("horse_tail", 30, 30, 120), *BLACK),
                        x=-130, z=170, ry=25))
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"horse_leg_{sx}_{sy}", 26, 26, 140), *WHITE),
                                x=sx * 80, y=sy * 30, z=0))
    # Mounted red nutcracker rider
    parts.append(s3d.at(s3d.material(s3d.box("rider_legs", 120, 80, 60), *RED),
                        x=-20, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("rider_torso", 90, 70, 110), *RED),
                        x=-20, z=310))
    parts.append(s3d.at(s3d.material(s3d.box("rider_head", 60, 60, 60), *SKIN),
                        x=-20, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("shako_hat", 70, 70, 50), *BLACK),
                        x=-20, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("shako_plume", 20, 20, 40), *BRASS),
                        x=-20, z=530))
    return s3d.assembly("xmas_nutcracker_toy_soldier_horse", *parts)
