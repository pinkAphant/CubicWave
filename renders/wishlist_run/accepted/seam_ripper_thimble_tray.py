"""Slim walnut desk tray with handled seam ripper and dimpled chrome thimble."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4628")
RED = ("plastic", "#C93238")
CHROME = ("chrome", "#D6DCE2")
CLEAR = ("glass", "#DCE8EE")

TRAY_W = 145
TRAY_D = 76
TRAY_H = 12


def build():
    parts = []
    # Slim walnut desk tray (145 x 76 x 12)
    tray_outer = s3d.at(s3d.material(s3d.box("tray_outer", TRAY_W, TRAY_D, TRAY_H), *WALNUT), z=0)
    tray_cav = s3d.at(s3d.box("tray_cav", TRAY_W - 12, TRAY_D - 12, 10), z=4)
    tray = s3d.cut(tray_outer, tray_cav)
    parts.append(tray)

    # Handled seam ripper lying flat on tray (z=4..14)
    with s3d.facets(8):
        ripper_handle = s3d.at(
            s3d.material(s3d.cylinder("ripper_handle", 14, 56), *RED),
            x=-56, y=-12, z=11, ry=90,
        )
        ripper_blade = s3d.at(
            s3d.material(s3d.box("ripper_blade", 24, 10, 4), *CHROME),
            x=6, y=-12, z=9,
        )
        ripper_cap = s3d.at(
            s3d.material(s3d.cylinder("ripper_clear_cap", 16, 22), *CLEAR),
            x=18, y=12, z=12, ry=90,
        )
        parts.extend([ripper_handle, ripper_blade, ripper_cap])

        # Dimpled chrome metal thimble (d=22, h=24)
        thimble = s3d.at(
            s3d.material(s3d.cylinder("chrome_thimble", 22, 24), *CHROME),
            x=48, y=12, z=4,
        )
        parts.append(thimble)

    return s3d.assembly("seam_ripper_thimble_tray", *parts)
