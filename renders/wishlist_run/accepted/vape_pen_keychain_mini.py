"""Pocket keychain mini vape seated at z=0 with chrome lanyard loop, ribbed orange shell, and stubby rubber drip tip."""
import sand3d as s3d

CHROME = ("chrome", "#BCC4CC")
ORANGE = ("plastic", "#E8842C")
RUBBER = ("rubber", "#242629")


def build():
    with s3d.facets(8):
        # Stubby rubber drip tip seated at z=0
        drip = s3d.at(
            s3d.material(s3d.cylinder("mini_drip_tip", 12, 14), *RUBBER),
            z=0,
        )

        # Ribbed orange plastic shell (24 mm dia x 44 mm)
        shell = s3d.at(
            s3d.material(s3d.cylinder("mini_orange_shell", 24, 44), *ORANGE),
            z=14,
        )

        # Chrome top lanyard loop (28 mm dia x 16 mm)
        loop = s3d.at(
            s3d.material(s3d.cylinder("chrome_lanyard_loop", 28, 16), *CHROME),
            z=58,
        )

    return s3d.assembly("vape_pen_keychain_mini", drip, shell, loop)
