"""380x380x1450 mm sci-fi biometric retina-scanner pedestal."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#383C42")
ALUMINIUM = ("aluminium", "#AEB4BA")
LASER = ("light", "#FF3828")


def build():
    parts = []
    # Bolted baseplate at z=0
    baseplate = s3d.at(
        s3d.material(s3d.box("baseplate", 380, 380, 36), *PAINTED_METAL),
        z=0,
    )
    parts.append(baseplate)

    # Tapered painted_metal column (z=36..1240)
    with s3d.facets(14):
        col_bot = s3d.at(s3d.circle(240), z=36)
        col_top = s3d.at(s3d.circle(160), z=1240)
        column = s3d.material(s3d.loft("retina_column", col_bot, col_top), *PAINTED_METAL)
        parts.append(column)

    # Tilted aluminium optical hood (z=1240..1450)
    hood = s3d.at(
        s3d.material(s3d.box("optical_hood", 240, 220, 210), *ALUMINIUM),
        z=1240,
    )
    parts.append(hood)

    # Glowing laser scan slit on front of hood (-Y)
    slit = s3d.at(
        s3d.material(s3d.box("laser_scan_slit", 160, 20, 24), *LASER),
        y=-114,
        z=1340,
    )
    parts.append(slit)

    return s3d.assembly("security_retina_pedestal", *parts)
