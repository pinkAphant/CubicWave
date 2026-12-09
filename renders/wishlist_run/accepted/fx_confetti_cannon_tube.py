"""Floor-base steel CO2 confetti launcher seated at z=0 with tilted chrome barrel and pressure gauge."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
CHROME = ("chrome", "#C0C8D0")
GAUGE = ("painted_metal", "#D42626")


def build():
    parts = []
    with s3d.facets(8):
        # Floor base plate seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("launcher_base", 240, 24), *STEEL), z=0)
        # Vertical support post
        post = s3d.at(s3d.material(s3d.cylinder("support_post", 48, 220), *STEEL), z=24)
        # Tilted chrome confetti barrel (480 mm long, 110 mm dia)
        barrel = s3d.at(
            s3d.material(s3d.cylinder("confetti_barrel", 110, 480), *CHROME),
            x=0,
            y=-240,
            z=240,
            rx=-65,
        )
        # Pressure gauge on side of post
        gauge = s3d.at(
            s3d.material(s3d.cylinder("pressure_gauge", 64, 24), *GAUGE),
            x=24,
            y=0,
            z=160,
            ry=90,
        )
        parts.extend([base, post, barrel, gauge])
    return s3d.assembly("fx_confetti_cannon_tube", *parts)
