"""Floor-standing green-screen mainframe TTY terminal pedestal."""
import sand3d as s3d

STEEL = ("painted_metal", "#5A626A")
HOOD = ("plastic", "#D4CCC0")
SCREEN = ("light", "#44DD66")
KEY = ("plastic", "#22252A")


def build():
    parts = []
    # Tapered steel column base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_foot", 520, 480, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 340, 320, 720), *STEEL), z=40))

    # Integrated sloped keyboard shelf
    parts.append(s3d.at(s3d.material(s3d.box("keyboard_shelf", 620, 260, 36), *STEEL), y=-260, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("key_bank", 420, 140, 16), *KEY), y=-270, z=796))

    # Swiveling CRT hood with glowing green screen
    parts.append(s3d.at(s3d.material(s3d.box("crt_hood", 540, 420, 380), *HOOD), y=40, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 420, 20, 280), *SCREEN), y=-176, z=820))

    return s3d.assembly("crt_green_tty_pedestal", *parts)
