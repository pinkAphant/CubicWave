"""Stylized low-poly carousel unicorn mount with spiral horn and brass pole."""
import sand3d as s3d

PASTEL = ("painted_metal", "#E8D8F0")
BRASS = ("brass", "#E8C44A")
MAGENTA = ("painted_metal", "#D44A8A")
EYE = ("glossy_plastic", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        # Brass pole seated at z=0
        pole = s3d.at(s3d.material(s3d.cylinder("carousel_pole", 48, 2180), *BRASS), x=0, y=0, z=0)
        parts.append(pole)

        # Leaping unicorn body (680 x 1560 x 2220)
        body = s3d.at(s3d.material(s3d.cylinder("unicorn_body", 340, 620), *PASTEL), x=0, y=-310, z=1080, rx=-90)
        neck = s3d.at(s3d.material(s3d.cylinder("unicorn_neck", 220, 380), *PASTEL), x=0, y=240, z=1220, rx=35)
        head = s3d.at(s3d.material(s3d.box("unicorn_head", 180, 280, 200), *PASTEL), x=0, y=480, z=1480)
        snout = s3d.at(s3d.material(s3d.box("unicorn_snout", 130, 140, 120), *PASTEL), x=0, y=650, z=1460)
        horn = s3d.at(s3d.material(s3d.cone("spiral_horn", 64, 260, d2=12), *BRASS), x=0, y=560, z=1660, rx=20)
        mane = s3d.at(s3d.material(s3d.box("flowing_mane", 120, 260, 220), *MAGENTA), x=0, y=320, z=1420, rx=25)
        eye_l = s3d.at(s3d.material(s3d.box("unicorn_eye_l", 24, 24, 24), *EYE), x=-84, y=540, z=1580)
        eye_r = s3d.at(s3d.material(s3d.box("unicorn_eye_r", 24, 24, 24), *EYE), x=84, y=540, z=1580)

        # Four leaping legs (front pair tucked forward, rear pair extended back)
        for side, sx in [("l", -110), ("r", 110)]:
            front = s3d.at(s3d.material(s3d.box(f"unicorn_leg_front_{side}", 90, 90, 340), *PASTEL), x=sx, y=220, z=880, rx=-35)
            rear = s3d.at(s3d.material(s3d.box(f"unicorn_leg_rear_{side}", 90, 90, 380), *PASTEL), x=sx, y=-260, z=860, rx=35)
            parts.extend([front, rear])

        # Swept tail
        tail = s3d.at(s3d.material(s3d.cone("unicorn_tail", 140, 360, d2=24), *MAGENTA), x=0, y=-340, z=1080, rx=115)

        parts.extend([body, neck, head, snout, horn, mane, eye_l, eye_r, tail])

    return s3d.assembly("ev_carousel_ride_unicorn_mount", *parts)
