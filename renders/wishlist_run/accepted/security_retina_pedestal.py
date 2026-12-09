"""Sci-fi biometric retina-scanner pedestal with tilted optical hood and laser slit."""
import sand3d as s3d

DARK = ("painted_metal", "#383C42")
ALU = ("aluminium", "#AEB4BA")
LASER = ("light", "#FF3828")


def build():
    parts = []
    with s3d.facets(14):
        base = s3d.at(s3d.material(s3d.cylinder("scanner_baseplate", 380, 40), *DARK), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("scanner_collar", 240, 60), *DARK), z=40)
        parts.extend([base, collar])

    # Tapered column (z=100..1180)
    col_bot = s3d.at(s3d.rect(180, 180), z=100)
    col_top = s3d.at(s3d.rect(130, 130), z=1180)
    column = s3d.material(s3d.loft("scanner_column", col_bot, col_top), *DARK)
    parts.append(column)

    # Glowing red laser scan slit on front face of column
    slit = s3d.at(s3d.material(s3d.box("laser_scan_slit", 16, 24, 420), *LASER), y=-82, z=620)
    parts.append(slit)

    # Tilted aluminium optical hood at top (z=1180..1450)
    hood = s3d.at(s3d.material(s3d.box("optical_hood", 260, 220, 180), *ALU), z=1270, rx=-18)
    parts.append(hood)

    return s3d.assembly("security_retina_pedestal", *parts)
