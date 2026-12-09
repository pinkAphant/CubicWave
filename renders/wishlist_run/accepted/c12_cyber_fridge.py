"""Rust C12 cyber skin fridge seated at z=0: electric violet and chrome armored industrial refrigerator with heavy latch handle, vents, and freezer door."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
DARK = ("painted_metal", "#23252A")
LED = ("light", "#38E8FF")


def build():
    parts = []
    # Armored violet body with recessed front door bay
    body = s3d.box("fridge_body", 750, 680, 1850)
    body = s3d.at(body, z=0)
    body = s3d.cut(body, s3d.at(s3d.box("door_bay", 670, 60, 1560), y=-340, z=140))
    parts.append(s3d.material(body, *VIOLET))

    # Chrome front door slab seated proud on the body front
    door = s3d.box("freezer_door", 650, 40, 1540)
    door = s3d.at(door, y=-320, z=150)
    parts.append(s3d.material(door, *CHROME))

    # Heavy latch handle bar on the door
    handle = s3d.box("latch_handle", 40, 40, 300)
    handle = s3d.at(handle, x=250, y=-360, z=900)
    parts.append(s3d.material(handle, *DARK))

    # Lower vent grille slats
    for i in range(4):
        slat = s3d.box(f"vent_slat_{i}", 500, 20, 30)
        slat = s3d.at(slat, y=-345, z=220 + i * 70)
        parts.append(s3d.material(slat, *DARK))

    # Glowing cyan status LED strip on the door
    led = s3d.box("status_led", 300, 16, 40)
    led = s3d.at(led, y=-344, z=1560)
    parts.append(s3d.material(led, *LED))

    return s3d.assembly("c12_cyber_fridge", *parts)
