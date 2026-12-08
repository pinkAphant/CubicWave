"""Glowing party plastic rolling tray with perimeter LED rim and pour spout."""
import sand3d as s3d

PLASTIC = ("plastic", "#20242A")
LED = ("light", "#FF44CC")


def build():
    parts = []
    # Main tray floor (260 x 160 x 10) + curved corner pour spout extension
    floor = s3d.at(s3d.material(s3d.box("tray_floor", 260, 160, 10), *PLASTIC), z=0)
    spout = s3d.at(s3d.material(s3d.box("pour_spout", 60, 60, 10), *PLASTIC), x=115, y=-65, z=0)
    parts.extend([floor, spout])

    # Perimeter walls (z=10..28)
    parts.append(s3d.at(s3d.material(s3d.box("wall_back", 260, 10, 18), *PLASTIC), y=75, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 10, 140, 18), *PLASTIC), x=-125, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 10, 140, 18), *PLASTIC), x=125, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_l", 180, 10, 18), *PLASTIC), x=-40, y=-75, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("wall_front_r", 40, 10, 18), *PLASTIC), x=120, y=-75, z=10))

    # Glowing pink LED rim strip along top edges (z=20..28)
    parts.append(s3d.at(s3d.material(s3d.box("led_back", 260, 10, 8), *LED), y=75, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("led_left", 10, 140, 8), *LED), x=-125, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("led_right", 10, 140, 8), *LED), x=125, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("led_front_l", 180, 10, 8), *LED), x=-40, y=-75, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("led_front_r", 40, 10, 8), *LED), x=120, y=-75, z=20))

    return s3d.assembly("rolling_tray_neon_led", *parts)
