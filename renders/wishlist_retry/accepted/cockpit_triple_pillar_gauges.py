"""A-pillar triple boost/oil/temp gauge pod with chrome bezels and amber backlights."""
import sand3d as s3d

PLASTIC = ("plastic", "#26282C")
CHROME = ("chrome", "#CFD6DC")
AMBER = ("light", "#FF9A28")

WIDTH = 140
DEPTH = 260
HEIGHT = 320


def build():
    parts = []

    # Contoured plastic A-pillar pod (140 x 260 x 320)
    pod = s3d.at(
        s3d.material(s3d.box("pillar_gauge_pod", WIDTH, DEPTH, HEIGHT), *PLASTIC),
        z=0,
    )
    parts.append(pod)

    # Three chrome-rimmed analog dials with amber backlights on front face (y = -130)
    with s3d.facets(12):
        for idx, dz in enumerate((70, 160, 250)):
            bezel = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_bezel_{idx}", 76, 14), *CHROME),
                x=0,
                y=-126,
                z=dz,
                rx=90,
            )
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"amber_backlight_{idx}", 60, 10), *AMBER),
                x=0,
                y=-134,
                z=dz,
                rx=90,
            )
            parts.extend([bezel, dial])

    return s3d.assembly("cockpit_triple_pillar_gauges", *parts)
