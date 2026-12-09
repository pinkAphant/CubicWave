"""Vertical 3-hole clown-face carnival beanbag toss board with easel legs and basket."""
import sand3d as s3d

SKY = ("painted_metal", "#38BDF8")
RED = ("velvet", "#EF4444")
YELLOW = ("painted_metal", "#FACC15")
WHITE = ("painted_metal", "#F8FAFC")
BLACK = ("painted_metal", "#1E293B")


def build():
    parts = []
    # Easel rear legs seated at z=0
    for sx in (-580, 580):
        leg = s3d.at(
            s3d.material(s3d.box(f"easel_rear_leg_{sx}", 48, 48, 1850), *SKY),
            x=sx,
            y=380,
            z=0,
            rx=-12,
        )
        parts.append(leg)

    # Front support feet
    for sx in (-580, 580):
        foot = s3d.at(
            s3d.material(s3d.box(f"easel_front_foot_{sx}", 60, 220, 40), *SKY),
            x=sx,
            y=-340,
            z=0,
        )
        parts.append(foot)

    # Main board (1400 x 60 x 1200) tilted back 12 deg, bottom at z=400
    board = s3d.at(
        s3d.material(s3d.box("carnival_board", 1400, 60, 1200), *SKY),
        y=120,
        z=400,
        rx=-12,
    )
    parts.append(board)

    # 3 circular scored cutouts (50, 100, 200) as contrasting rings on board front
    with s3d.facets(8):
        for i, (hx, d) in enumerate(((-420, 120), (0, 180), (420, 240))):
            ring = s3d.at(
                s3d.material(s3d.torus(f"score_ring_{i}", d, 24), *YELLOW),
                x=hx,
                y=80,
                z=1000,
                rx=78,
            )
            parts.append(ring)

    # Clown face painted accents (eyes, nose, smile)
    for sx in (-220, 220):
        eye = s3d.at(
            s3d.material(s3d.box(f"clown_eye_{sx}", 90, 16, 90), *WHITE),
            x=sx,
            y=76,
            z=1320,
            rx=-12,
        )
        parts.append(eye)
    nose = s3d.at(
        s3d.at(s3d.material(s3d.box("clown_nose", 80, 24, 80), *RED), rx=-12, y=76, z=1220),
    )
    parts.append(nose)
    smile = s3d.at(
        s3d.material(s3d.box("clown_smile", 360, 16, 40), *BLACK),
        y=76,
        z=1120,
        rx=-12,
    )
    parts.append(smile)

    # Bottom counter basket holding red beanbags
    basket = s3d.at(
        s3d.material(s3d.box("beanbag_basket", 480, 260, 180), *YELLOW),
        y=-120,
        z=40,
    )
    parts.append(basket)
    with s3d.facets(6):
        for i, bx in enumerate((-120, 0, 120)):
            bag = s3d.at(
                s3d.material(s3d.sphere(f"beanbag_{i}", 110), *RED),
                x=bx,
                y=-120,
                z=180,
            )
            parts.append(bag)

    return s3d.assembly("fest_beanbag_cornhole_carnival", *parts)
