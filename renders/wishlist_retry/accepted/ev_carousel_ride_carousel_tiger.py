"""Stylized low-poly leaping Bengal tiger carousel mount with brass pole."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E06820")
STRIPE = ("painted_metal", "#1E2024")
BRASS = ("brass", "#D8AE42")
WHITE = ("painted_metal", "#F4F0E6")

WIDTH = 720
DEPTH = 1600
HEIGHT = 1820


def build():
    parts = []
    # Vertical brass pole seated at z=0
    with s3d.facets(12):
        pole_base = s3d.at(s3d.material(s3d.cylinder("brass_pole_base", 220, 48), *BRASS), x=0, y=0, z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("brass_pole", 56, HEIGHT - 48), *BRASS), x=0, y=0, z=48)
        parts.extend([pole_base, pole])

    # Leaping Bengal tiger body (z=620..1020)
    body = s3d.at(s3d.material(s3d.box("tiger_body", 340, 760, 400), *ORANGE), x=0, y=40, z=620)
    chest = s3d.at(s3d.material(s3d.box("tiger_chest", 380, 260, 420), *ORANGE), x=0, y=-320, z=640)
    head = s3d.at(s3d.material(s3d.box("tiger_head", 280, 260, 240), *ORANGE), x=0, y=-480, z=920)
    snout = s3d.at(s3d.material(s3d.box("tiger_snout", 160, 120, 120), *WHITE), x=0, y=-640, z=940)
    parts.extend([body, chest, head, snout])

    # Ears
    for side, sx in [("left", -1), ("right", 1)]:
        ear = s3d.at(s3d.material(s3d.box(f"tiger_ear_{side}", 70, 60, 90), *ORANGE), x=sx * 95, y=-440, z=1140)
        parts.append(ear)

    # Front & rear leaping legs (reaching y=-720..+800)
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            front_leg = s3d.at(s3d.material(s3d.cylinder(f"front_leg_{side}", 90, 340), *ORANGE), x=sx * 120, y=-420, z=680, rx=65)
            rear_leg = s3d.at(s3d.material(s3d.cylinder(f"rear_leg_{side}", 96, 420), *ORANGE), x=sx * 125, y=380, z=620, rx=-55)
            parts.extend([front_leg, rear_leg])

    # Curved tail reaching y=+800
    with s3d.facets(8):
        tail = s3d.at(s3d.material(s3d.cylinder("tiger_tail", 64, 480), *ORANGE), x=0, y=380, z=880, rx=-72)
        parts.append(tail)

    # Dark stripe plates on flanks
    for side, sx in [("left", -1), ("right", 1)]:
        for idx, sy in enumerate([-160, 20, 200]):
            stripe = s3d.at(s3d.material(s3d.box(f"stripe_{side}_{idx}", 24, 48, 220), *STRIPE), x=sx * 172, y=sy, z=700)
            parts.append(stripe)

    return s3d.assembly("ev_carousel_ride_carousel_tiger", *parts)
