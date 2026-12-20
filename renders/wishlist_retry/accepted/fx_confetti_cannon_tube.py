"""Floor-base steel CO2 confetti launcher seated at z=0 with tilted chrome barrel and pressure gauge."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
CHROME = ("chrome", "#C0C8D0")
BRASS = ("brass", "#D6A84C")
GAUGE = ("ceramic", "#F2F2EC")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("launcher_foot", 240, 24), *STEEL), z=0)
        pedestal = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 110, 180), *STEEL), z=24)
        yoke = s3d.at(s3d.material(s3d.box("barrel_yoke", 140, 120, 40), *STEEL), z=204)
        parts.extend([base, pedestal, yoke])

        # Tilted chrome barrel seated cleanly into yoke at z=204..480
        barrel = s3d.at(
            s3d.material(s3d.cylinder("chrome_barrel", 90, 276), *CHROME),
            x=0,
            y=0,
            z=204,
            rx=-22,
        )
        parts.append(barrel)

        # Brass pressure gauge on front of pedestal
        with s3d.facets(6):
            gauge = s3d.at(
                s3d.material(s3d.cylinder("pressure_gauge", 68, 28), *GAUGE),
                x=0,
                y=-54,
                z=120,
                rx=90,
            )
            parts.append(gauge)

    return s3d.assembly("fx_confetti_cannon_tube", *parts)
