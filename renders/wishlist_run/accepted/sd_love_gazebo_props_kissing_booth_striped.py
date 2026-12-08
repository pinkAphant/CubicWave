"""Vintage Valentine kissing booth kiosk with striped awning and heart signs."""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
RED = ("fabric", "#D82238")
WHITE = ("fabric", "#FFFFFF")
METAL = ("painted_metal", "#C81E38")
BULB = ("light", "#FFE088")

W, D, H = 1150, 720, 2150


def build():
    parts = []
    # Pine plank counter seated at z=0
    counter = s3d.at(s3d.material(s3d.box("pine_counter", 1150, 720, 960), *PINE), z=0)
    parts.append(counter)

    # Twin painted_metal heart signboards on front
    for sx in (-340, 340):
        heart = s3d.at(s3d.material(s3d.box(f"heart_sign_{sx}", 220, 24, 220), *METAL), x=sx, y=-372, z=1180)
        parts.append(heart)

    # Striped awning roof (z=1420..1520)
    for i in range(6):
        sx = -480 + i * 192
        mat = RED if i % 2 == 0 else WHITE
        stripe = s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 180, 720, 100), *mat), x=sx, z=1420)
        parts.append(stripe)

    # Top marquee header (z=1520..2050)
    marquee = s3d.at(s3d.material(s3d.box("marquee_header", 1150, 120, 530), *METAL), y=240, z=1520)
    parts.append(marquee)

    # Marquee bulbs (reaching z=2150)
    for sx in (-420, -140, 140, 420):
        bulb = s3d.at(s3d.material(s3d.box(f"marquee_bulb_{sx}", 60, 60, 100), *BULB), x=sx, y=170, z=2050)
        parts.append(bulb)

    return s3d.assembly("sd_love_gazebo_props_kissing_booth_striped", *parts)
