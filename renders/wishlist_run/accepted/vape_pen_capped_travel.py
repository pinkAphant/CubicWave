"""Fountain-pen style painted_metal travel vape seated at z=0 with removable chrome pocket clip collar and vented mouthpiece cap."""
import sand3d as s3d

PAINTED = ("painted_metal", "#283848")
CHROME = ("chrome", "#C2CAD2")
GLASS = ("glass", "#D8EEF4")
LED = ("light", "#FF4258")


def build():
    with s3d.facets(12):
        # Lower battery tube (z=0..92)
        battery = s3d.at(s3d.material(s3d.cylinder("battery_tube", 20, 92), *PAINTED), z=0)

        # Chrome pocket clip collar (z=92..104)
        collar = s3d.at(s3d.material(s3d.cylinder("chrome_collar", 22, 12), *CHROME), z=92)

        # Clear glass cartridge (z=104..122)
        cartridge = s3d.at(s3d.material(s3d.cylinder("glass_cartridge", 16, 18), *GLASS), z=104)

        # Vented mouthpiece cap (z=122..136)
        mouthpiece = s3d.at(s3d.material(s3d.cylinder("vented_mouthpiece", 18, 14), *PAINTED), z=122)

    # Pocket clip arm on collar (offset in X so no coplanar face with collar)
    clip = s3d.at(s3d.material(s3d.box("pocket_clip", 4, 6, 28), *CHROME), x=11, z=84)

    # Glowing fire button on battery tube
    button = s3d.at(s3d.material(s3d.box("fire_button", 6, 6, 10), *LED), x=9, z=24)

    return s3d.assembly("vape_pen_capped_travel", battery, collar, cartridge, mouthpiece, clip, button)
