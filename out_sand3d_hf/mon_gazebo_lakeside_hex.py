"""Hexagonal timber lakeside gazebo (3000x3000x3600 mm): concrete pier blocks,
raised pine deck with entry step, walnut posts with knee braces, perimeter
benches, six-facet shingle roof cone and brass weather ball."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
PINE = ("pine", "#C9A566")
WALNUT = ("walnut", "#5E3A20")
BRASS = ("brass", "#C9963B")

DECK_Z, DECK_H = 240, 120
POST_Z, POST_H = 360, 2200
ROOF_Z, ROOF_H = 2560, 940
POST_R = 1200
ANGLES = [k * 60 for k in range(6)]


def _hex_xy(r, deg):
    a = math.radians(deg)
    return r * math.cos(a), r * math.sin(a)


def build():
    parts = []

    for i, ang in enumerate(ANGLES):
        px, py = _hex_xy(1150, ang)
        pier = s3d.at(s3d.box(f"pier_block_{i}", 220, 220, 240), x=px, y=py, z=0)
        parts.append(s3d.material(pier, *CONCRETE))

    # deck hex rotated 30 deg so its vertices reach y=+-1500
    with s3d.facets(6):
        deck = s3d.cylinder("pine_deck", 3000, DECK_H)
    deck = s3d.at(deck, rz=30, z=DECK_Z)
    parts.append(s3d.material(deck, *PINE))

    step = s3d.at(s3d.box("entry_step", 900, 420, DECK_Z), x=0, y=1270, z=0)
    parts.append(s3d.material(step, *PINE))

    for i, ang in enumerate(ANGLES):
        px, py = _hex_xy(POST_R, ang)
        post = s3d.at(s3d.box(f"walnut_post_{i}", 120, 120, POST_H), x=px, y=py, z=POST_Z)
        parts.append(s3d.material(post, *WALNUT))
        # diagonal knee brace tying post top into the roof cone
        bx, by = _hex_xy(1000, ang)
        brace = s3d.at(s3d.box(f"knee_brace_{i}", 60, 60, 560),
                       ry=45, rz=ang, x=bx, y=by, z=2130)
        parts.append(s3d.material(brace, *WALNUT))

    # built-in perimeter benches on 4 sides (tangent to the hex edges)
    for i, ang in enumerate([0, 120, 180, 240]):
        th = ang + 30
        bx, by = _hex_xy(950, th)
        seat = s3d.at(s3d.box(f"bench_seat_{i}", 700, 360, 70),
                      rz=th + 90, x=bx, y=by, z=740)
        parts.append(s3d.material(seat, *PINE))
        apron = s3d.at(s3d.box(f"bench_apron_{i}", 700, 60, 380),
                       rz=th + 90, x=bx, y=by, z=360)
        parts.append(s3d.material(apron, *PINE))

    # roof hex vertices on X so the cone spans x=+-1500
    with s3d.facets(6):
        roof = s3d.cone("shingle_roof", 3000, ROOF_H)
    roof = s3d.at(roof, z=ROOF_Z)
    parts.append(s3d.material(roof, *WALNUT))

    with s3d.facets(10):
        ball = s3d.sphere("weather_ball", 200)
    ball = s3d.at(ball, z=3400)
    parts.append(s3d.material(ball, *BRASS))

    return s3d.assembly("mon_gazebo_lakeside_hex", *parts)
