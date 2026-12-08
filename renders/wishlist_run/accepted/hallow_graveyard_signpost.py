"""Crooked wooden Haunted Trail directional signpost with 3 arrow boards and a perched crow."""
import sand3d as s3d

OAK = ("oak", "#4A2C1A")
CROW = ("plastic", "#141619")
BEAK = ("brass", "#D4A446")


def build():
    parts = []
    # Leaning oak post seated at z=0
    with s3d.facets(8):
        post = s3d.at(
            s3d.material(s3d.cylinder("oak_signpost_post", 90, 1380), *OAK),
            x=0,
            y=0,
            z=0,
            ry=4,
        )
        parts.append(post)

    # 3 angled arrow boards ("Crypt", "Swamp", "Witch Hollow")
    for i, (bz, bx, ang) in enumerate([(380, 20, -6), (640, -20, 8), (900, 25, -10)]):
        board = s3d.at(
            s3d.material(s3d.box(f"arrow_board_{i}", 340, 24, 86), *OAK),
            x=bx,
            y=-48,
            z=bz,
            rz=ang,
        )
        parts.append(board)

    # Perched crow on top of post
    with s3d.facets(8):
        crow_body = s3d.at(
            s3d.material(s3d.sphere("crow_body", 110), *CROW),
            x=0,
            y=0,
            z=1240,
        )
        crow_head = s3d.at(
            s3d.material(s3d.sphere("crow_head", 68), *CROW),
            x=0,
            y=-36,
            z=1300,
        )
        crow_beak = s3d.at(
            s3d.material(s3d.cone("crow_beak", 22, 36, d2=4), *BEAK),
            x=0,
            y=-64,
            z=1326,
            rx=90,
        )
        parts.extend([crow_body, crow_head, crow_beak])

    return s3d.assembly("hallow_graveyard_signpost", *parts)
