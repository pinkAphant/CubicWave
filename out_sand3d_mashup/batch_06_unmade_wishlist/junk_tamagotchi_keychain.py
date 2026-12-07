"""Retro egg-shaped digital pet keychain with LCD screen, three buttons, and chain (54x22x74 mm)."""
import sand3d as s3d

SHELL = ("glossy_plastic", "#42B8E8")
BEZEL = ("plastic", "#FFE14D")
SCREEN = ("plastic", "#A8B89C")
BTN = ("plastic", "#FF5983")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.sphere("pet_egg", 54), *SHELL))
        parts.append(s3d.at(s3d.material(s3d.torus("key_loop", 16, 4), *CHROME), z=54, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("lcd_bezel", 32, 10, 26), *BEZEL), y=-22, z=22))
    parts.append(s3d.at(s3d.material(s3d.box("lcd_screen", 24, 12, 18), *SCREEN), y=-23, z=26))
    with s3d.facets(8):
        for i, bx in enumerate((-10, 0, 10)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pet_btn_{i}", 6), *BTN), x=bx, y=-25, z=12))
    return s3d.assembly("junk_tamagotchi_keychain", *parts)
